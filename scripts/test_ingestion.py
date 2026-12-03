
from app.core.database import SessionLocal
from app.services.ingestion import ingest_document


def main() -> None:
    content = """
    Kubernetes API Deprecation Test

    Kubernetes periodically deprecates API versions.
    Applications using removed API versions must migrate
    to supported API versions before upgrading their clusters.

    Always check the Kubernetes release documentation
    for the applicable version and migration guidance.
    """

    with SessionLocal() as db:
        first = ingest_document(
            db,
            source_name="ResolveIQ ingestion smoke test",
            source_url="https://example.invalid/resolveiq-smoke-test",
            title="Synthetic Kubernetes API migration test",
            content=content,
            validity_status="unknown",
            version_scope_status="unknown",
        )

        print("First ingestion:", first)

        second = ingest_document(
            db,
            source_name="ResolveIQ ingestion smoke test",
            source_url="https://example.invalid/resolveiq-smoke-test",
            title="Synthetic Kubernetes API migration test",
            content=content,
            validity_status="unknown",
            version_scope_status="unknown",
        )

        print("Second ingestion:", second)

        assert first.document_id == second.document_id
        assert first.revision_id == second.revision_id
        assert second.already_ingested is True

        print("Idempotency test passed.")


if __name__ == "__main__":
    main()
