
from datetime import datetime, timezone

from app.core.database import SessionLocal
from app.models.ticket import Ticket
from app.services.retrieval import retrieve_evidence


def main() -> None:
    test_cases = [
        {
            "name": "Applicable evidence",
            "version": "1.22.0",
            "incident_at": datetime(2021, 9, 1, tzinfo=timezone.utc),
            "expected_count": 1,
        },
        {
            "name": "Version below applicability",
            "version": "1.21.0",
            "incident_at": datetime(2021, 9, 1, tzinfo=timezone.utc),
            "expected_count": 0,
        },
        {
            "name": "Incident before validity date",
            "version": "1.22.0",
            "incident_at": datetime(2021, 8, 3, tzinfo=timezone.utc),
            "expected_count": 0,
        },
    ]

    description = (
        "Our application submits Ingress manifests using "
        "networking.k8s.io/v1beta1. The Kubernetes API server "
        "returns an error because this API version is no longer "
        "served. The manifests were not migrated."
    )

    with SessionLocal() as db:
        for case in test_cases:
            ticket = Ticket(
                title="Ingress API requests failing",
                description=description,
                cluster_version=case["version"],
                incident_at=case["incident_at"],
            )

            evidence = retrieve_evidence(
                db,
                ticket=ticket,
                top_k=5,
            )

            passed = len(evidence) == case["expected_count"]

            print(
                f"{'PASS' if passed else 'FAIL'}: {case['name']} "
                f"(retrieved {len(evidence)}, "
                f"expected {case['expected_count']})"
            )

            if not passed:
                raise AssertionError(
                    f"Retrieval test failed: {case['name']}"
                )


if __name__ == "__main__":
    main()
