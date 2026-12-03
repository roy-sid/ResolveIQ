
import re
from dataclasses import dataclass

from sqlalchemy import Integer, and_, cast, func, or_, select
from sqlalchemy.orm import Session

from app.models.document_chunk import DocumentChunk
from app.models.ticket import Ticket
from app.services.embedding import EmbeddingService


@dataclass(frozen=True)
class RetrievedEvidence:
    chunk_id: int
    revision_id: int
    content: str
    distance: float


def _parse_version(version: str) -> tuple[int, int, int]:
    """Convert a Kubernetes version into numeric components."""

    match = re.fullmatch(r"v?(\d+)\.(\d+)(?:\.(\d+))?", version)

    if not match:
        raise ValueError(f"Invalid Kubernetes version: {version}")

    major, minor, patch = match.groups()

    return int(major), int(minor), int(patch or 0)


def _version_parts(column):
    """Extract numeric major, minor and patch components in PostgreSQL."""

    normalized = func.regexp_replace(column, r"^v", "")

    major = cast(func.split_part(normalized, ".", 1), Integer)
    minor = cast(func.split_part(normalized, ".", 2), Integer)

    patch_text = func.nullif(
        func.split_part(normalized, ".", 3),
        "",
    )
    patch = cast(func.coalesce(patch_text, "0"), Integer)

    return major, minor, patch


def _version_lte(column, target: tuple[int, int, int]):
    """SQL expression: stored version <= target version."""

    major, minor, patch = _version_parts(column)
    target_major, target_minor, target_patch = target

    return or_(
        major < target_major,
        and_(
            major == target_major,
            minor < target_minor,
        ),
        and_(
            major == target_major,
            minor == target_minor,
            patch <= target_patch,
        ),
    )


def _version_gte(column, target: tuple[int, int, int]):
    """SQL expression: stored version >= target version."""

    major, minor, patch = _version_parts(column)
    target_major, target_minor, target_patch = target

    return or_(
        major > target_major,
        and_(
            major == target_major,
            minor > target_minor,
        ),
        and_(
            major == target_major,
            minor == target_minor,
            patch >= target_patch,
        ),
    )


def retrieve_evidence(
    db: Session,
    *,
    ticket: Ticket,
    top_k: int = 5,
) -> list[RetrievedEvidence]:
    """Retrieve semantically relevant evidence applicable to a ticket."""

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    ticket_version = _parse_version(ticket.cluster_version)

    embedding_service = EmbeddingService()

    query_embedding = embedding_service.embed(
        ticket.description,
        task_type="RETRIEVAL_QUERY",
    )

    distance = DocumentChunk.embedding.cosine_distance(
        query_embedding
    ).label("distance")

    statement = (
        select(
            DocumentChunk.id,
            DocumentChunk.revision_id,
            DocumentChunk.content,
            distance,
        )
        .where(
            DocumentChunk.embedding.is_not(None),
            DocumentChunk.validity_status == "known",
            DocumentChunk.valid_from <= ticket.incident_at,
            or_(
                DocumentChunk.valid_until.is_(None),
                DocumentChunk.valid_until > ticket.incident_at,
            ),
            DocumentChunk.version_scope_status == "known",
            or_(
                DocumentChunk.kubernetes_version_min.is_(None),
                _version_lte(
                    DocumentChunk.kubernetes_version_min,
                    ticket_version,
                ),
            ),
            or_(
                DocumentChunk.kubernetes_version_max.is_(None),
                _version_gte(
                    DocumentChunk.kubernetes_version_max,
                    ticket_version,
                ),
            ),
        )
        .order_by(distance.asc())
        .limit(top_k)
    )

    rows = db.execute(statement).all()

    return [
        RetrievedEvidence(
            chunk_id=row.id,
            revision_id=row.revision_id,
            content=row.content,
            distance=float(row.distance),
        )
        for row in rows
    ]
