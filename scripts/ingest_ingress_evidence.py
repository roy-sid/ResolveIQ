from datetime import datetime, timezone
from pathlib import Path

from app.core.database import SessionLocal
from app.services.ingestion import ingest_document


SOURCE_FILE = Path(
    "data/source_documents/kubernetes/v1.22/ingress-api-removal.md"
)

SOURCE_URL = (
    "https://raw.githubusercontent.com/kubernetes/website/"
    "release-1.25/content/en/docs/reference/using-api/"
    "deprecation-guide.md#ingress-v122"
)


def main() -> None:
    if not SOURCE_FILE.exists():
        raise FileNotFoundError(SOURCE_FILE)

    content = SOURCE_FILE.read_text(encoding="utf-8")

    with SessionLocal() as db:
        result = ingest_document(
            db,
            source_name="Kubernetes",
            source_url=SOURCE_URL,
            title="Kubernetes Ingress API removal in v1.22",
            content=content,
            revision_label="v1.22-ingress-removal",
            validity_status="known",
            valid_from=datetime(
                2021, 8, 4, tzinfo=timezone.utc
            ),
            valid_until=None,
            version_scope_status="known",
            kubernetes_version_min="1.22.0",
            kubernetes_version_max=None,
        )

    print("Ingestion result:", result)


if __name__ == "__main__":
    main()