
import hashlib
from pathlib import Path

from app.core.database import SessionLocal
from app.services.ingestion import ingest_document


SOURCE_FILE = Path(
    "data/source_documents/kubernetes/v1.25/deprecation-guide.md"
)

SOURCE_URL = (
    "https://raw.githubusercontent.com/kubernetes/website/"
    "release-1.25/content/en/docs/reference/using-api/"
    "deprecation-guide.md"
)

S3_BUCKET = "resolveiq-k8s-docs-814404478251-ap-southeast-2-an"

S3_KEY = (
    "kubernetes/v1.25/deprecation-guide/"
    "sha256-965f5513a4008d68bf807a68d64141fdb857a0e972182243"
    "c3f6cf790a8bb41a.md"
)

S3_VERSION_ID = "EezR4xoypX1ybtpmbtOELAAyNulpeIrk"


def main() -> None:
    if not SOURCE_FILE.exists():
        raise FileNotFoundError(
            f"Source document not found: {SOURCE_FILE}"
        )

    raw_content = SOURCE_FILE.read_bytes()

    content_hash = hashlib.sha256(raw_content).hexdigest()
    content = raw_content.decode("utf-8")

    print("Source SHA-256:", content_hash)

    with SessionLocal() as db:
        result = ingest_document(
            db,
            source_name="Kubernetes",
            source_url=SOURCE_URL,
            title="Deprecated API Migration Guide",
            content=content,
            revision_label="release-1.25",
            source_content_hash=content_hash,
            existing_s3_bucket=S3_BUCKET,
            existing_s3_key=S3_KEY,
            existing_s3_version_id=S3_VERSION_ID,
            validity_status="unknown",
            version_scope_status="unknown",
        )

    print("Ingestion result:", result)


if __name__ == "__main__":
    main()
