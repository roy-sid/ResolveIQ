
import hashlib
import os
from dataclasses import dataclass
from datetime import datetime

import boto3
from botocore.exceptions import ClientError
from dotenv import load_dotenv
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.document_revision import DocumentRevision
from app.models.document_chunk import DocumentChunk
from app.services.chunking import split_into_chunks
from app.services.embedding import EmbeddingService


@dataclass(frozen=True)
class IngestionResult:
    document_id: int
    revision_id: int
    chunk_count: int
    already_ingested: bool


def ingest_document(
    db: Session,
    *,
    source_name: str,
    source_url: str,
    title: str,
    content: str,
    source_content_hash: str | None = None,
    existing_s3_bucket: str | None = None,
    existing_s3_key: str | None = None,
    existing_s3_version_id: str | None = None,
    document_type: str = "documentation",
    revision_label: str | None = None,
    source_published_at: datetime | None = None,
    validity_status: str = "unknown",
    valid_from: datetime | None = None,
    valid_until: datetime | None = None,
    version_scope_status: str = "unknown",
    kubernetes_version_min: str | None = None,
    kubernetes_version_max: str | None = None,
) -> IngestionResult:

    load_dotenv()

    # Validate document content.
    if not content.strip():
        raise ValueError("Document content cannot be empty.")

    # Validate temporal metadata.
    if validity_status not in {"known", "unknown"}:
        raise ValueError("Invalid validity_status.")

    if validity_status == "known" and valid_from is None:
        raise ValueError("Known validity requires valid_from.")

    if valid_from and valid_until and valid_until <= valid_from:
        raise ValueError("valid_until must be later than valid_from.")

    # Validate version metadata.
    if version_scope_status not in {"known", "unknown"}:
        raise ValueError("Invalid version_scope_status.")

    # Determine whether an existing S3 object was supplied.
    external_s3_values = (
        existing_s3_bucket,
        existing_s3_key,
        existing_s3_version_id,
    )

    using_existing_s3_object = any(
        value is not None for value in external_s3_values
    )

    if using_existing_s3_object and not all(external_s3_values):
        raise ValueError(
            "Existing S3 bucket, key and version ID "
            "must be provided together."
        )

    # Calculate the content checksum.
    computed_content_hash = hashlib.sha256(
        content.encode("utf-8")
    ).hexdigest()

    if source_content_hash is not None:
        if len(source_content_hash) != 64:
            raise ValueError("Invalid SHA-256 content hash.")

        if source_content_hash != computed_content_hash:
            raise ValueError(
                "Provided source checksum does not match document content."
            )

        content_hash = source_content_hash
    else:
        content_hash = computed_content_hash

    # Resolve the S3 bucket.
    bucket = (
        existing_s3_bucket
        if using_existing_s3_object
        else os.getenv("S3_BUCKET_NAME")
    )

    if not bucket:
        raise RuntimeError("S3_BUCKET_NAME is not configured.")

    # Find or create the document record.
    document = db.scalar(
        select(Document).where(Document.source_url == source_url)
    )

    try:
        if document is None:
            document = Document(
                source_name=source_name,
                source_url=source_url,
                title=title,
                document_type=document_type,
            )

            db.add(document)
            db.flush()

        # Check whether this exact content revision already exists.
        existing_revision = db.scalar(
            select(DocumentRevision).where(
                DocumentRevision.document_id == document.id,
                DocumentRevision.content_hash == content_hash,
            )
        )

        if existing_revision is not None:
            chunk_count = db.scalar(
                select(func.count(DocumentChunk.id)).where(
                    DocumentChunk.revision_id == existing_revision.id
                )
            )

            return IngestionResult(
                document_id=document.id,
                revision_id=existing_revision.id,
                chunk_count=chunk_count or 0,
                already_ingested=True,
            )

        # Split the document into chunks.
        chunks = split_into_chunks(content)

        if not chunks:
            raise ValueError("Document produced no chunks.")

        # Generate embeddings in batches.
        embedding_service = EmbeddingService()
        vectors: list[list[float]] = []

        for start in range(0, len(chunks), 50):
            batch = chunks[start:start + 50]

            batch_vectors = embedding_service.embed_many(
                [chunk.content for chunk in batch],
                task_type="RETRIEVAL_DOCUMENT",
            )

            vectors.extend(batch_vectors)

        # Ensure every chunk has a corresponding embedding.
        if len(chunks) != len(vectors):
            raise RuntimeError(
                "Chunk count and embedding count do not match."
            )

        # Connect to S3.
        s3 = boto3.client(
            "s3",
            region_name=os.getenv("AWS_DEFAULT_REGION"),
        )

        if using_existing_s3_object:
            # Reuse the exact S3 object already uploaded.
            # Do not create another S3 object.

            assert existing_s3_key is not None
            assert existing_s3_version_id is not None

            s3_key = existing_s3_key
            s3_version_id = existing_s3_version_id

            existing_object = s3.head_object(
                Bucket=bucket,
                Key=s3_key,
                VersionId=s3_version_id,
            )

            stored_hash = existing_object.get(
                "Metadata", {}
            ).get("sha256")

            if stored_hash != content_hash:
                raise RuntimeError(
                    "S3 object checksum does not match source content."
                )

        else:
            # Store a new document in S3.
            s3_key = f"documents/{document.id}/{content_hash}.txt"

            s3_version_id = None

            # Avoid creating another S3 version on retries.
            try:
                existing_object = s3.head_object(
                    Bucket=bucket,
                    Key=s3_key,
                )

                stored_hash = existing_object.get(
                    "Metadata", {}
                ).get("sha256")

                if stored_hash != content_hash:
                    raise RuntimeError(
                        "Existing S3 object has an unexpected content hash."
                    )

                s3_version_id = existing_object.get("VersionId")

            except ClientError as exc:
                error_code = str(
                    exc.response.get("Error", {}).get("Code", "")
                )

                if error_code not in {"404", "NoSuchKey", "NotFound"}:
                    raise

                upload_result = s3.put_object(
                    Bucket=bucket,
                    Key=s3_key,
                    Body=content.encode("utf-8"),
                    ContentType="text/plain; charset=utf-8",
                    Metadata={"sha256": content_hash},
                )

                s3_version_id = upload_result.get("VersionId")

        # Create the document revision.
        revision = DocumentRevision(
            document_id=document.id,
            revision_label=revision_label,
            content_hash=content_hash,
            s3_bucket=bucket,
            s3_key=s3_key,
            s3_version_id=s3_version_id,
            source_published_at=source_published_at,
        )

        db.add(revision)
        db.flush()

        # Store chunks and their embeddings.
        for chunk, vector in zip(chunks, vectors):
            db.add(
                DocumentChunk(
                    revision_id=revision.id,
                    chunk_index=chunk.index,
                    content=chunk.content,
                    validity_status=validity_status,
                    valid_from=valid_from,
                    valid_until=valid_until,
                    version_scope_status=version_scope_status,
                    kubernetes_version_min=kubernetes_version_min,
                    kubernetes_version_max=kubernetes_version_max,
                    embedding=vector,
                )
            )

        db.commit()

        return IngestionResult(
            document_id=document.id,
            revision_id=revision.id,
            chunk_count=len(chunks),
            already_ingested=False,
        )

    except Exception:
        db.rollback()
        raise
