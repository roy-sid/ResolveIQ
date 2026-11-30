
import pytest
from pydantic import ValidationError

from app.schemas.ticket import TicketRequest


valid_response = {
    "title": "Bug after X edit",
    "description": "The software started behaving oddly after X edits",
    "cluster_version": "1.25",
    "incident_at": "2026-11-25T21:00:00+05:30",
}

invalid_response = {
    **valid_response,
    "title": "a1",
}


# 1. Valid input should be accepted
def test_ticket_schema_accepts_valid_input():
    ticket = TicketRequest(**valid_response)

    assert ticket.title == valid_response["title"]
    assert ticket.cluster_version == "1.25"


# 2. Invalid title should be rejected
def test_ticket_schema_rejects_short_title():
    with pytest.raises(ValidationError):
        TicketRequest(**invalid_response)


# 3. Optional fields should be allowed to remain absent
def test_ticket_schema_accepts_missing_optional_fields():
    ticket = TicketRequest(**valid_response)

    assert ticket.api_group_version is None
    assert ticket.affected_resource is None
    assert ticket.affected_endpoint is None
    assert ticket.http_status_code is None
    assert ticket.environment is None
    assert ticket.additional_context is None


# 4. HTTP status code below 100 should be rejected
def test_ticket_schema_rejects_status_code_below_range():
    response = {
        **valid_response,
        "http_status_code": 99,
    }

    with pytest.raises(ValidationError):
        TicketRequest(**response)


# 5. HTTP status code above 599 should be rejected
def test_ticket_schema_rejects_status_code_above_range():
    response = {
        **valid_response,
        "http_status_code": 600,
    }

    with pytest.raises(ValidationError):
        TicketRequest(**response)


# 6. Datetime without timezone should be rejected
def test_ticket_schema_rejects_naive_datetime():
    response = {
        **valid_response,
        "incident_at": "2026-11-25T21:00:00",
    }

    with pytest.raises(ValidationError):
        TicketRequest(**response)


# 7. Unexpected fields should be rejected
def test_ticket_schema_rejects_extra_fields():
    response = {
        **valid_response,
        "unexpected_field": "some value",
    }

    with pytest.raises(ValidationError):
        TicketRequest(**response)


# 8. Additional context exceeding 500 characters should be rejected
def test_ticket_schema_rejects_long_additional_context():
    response = {
        **valid_response,
        "additional_context": "a" * 501,
    }

    with pytest.raises(ValidationError):
        TicketRequest(**response)


# 9. Valid Kubernetes cluster version should be accepted
@pytest.mark.parametrize(
    "version",
    ["1.25", "v1.25", "1.25.3", "v1.25.3"],
)
def test_ticket_schema_accepts_valid_cluster_version(version):
    response = {
        **valid_response,
        "cluster_version": version,
    }

    ticket = TicketRequest(**response)

    assert ticket.cluster_version == version


# 10. Invalid Kubernetes cluster version should be rejected
@pytest.mark.parametrize(
    "version",
    ["latest", "1", "v1", "abc", "1.25.beta"],
)
def test_ticket_schema_rejects_invalid_cluster_version(version):
    response = {
        **valid_response,
        "cluster_version": version,
    }

    with pytest.raises(ValidationError):
        TicketRequest(**response)


# 11. Missing Kubernetes cluster version should be rejected
def test_ticket_schema_rejects_missing_cluster_version():
    response = {
        **valid_response,
    }
    del response["cluster_version"]

    with pytest.raises(ValidationError):
        TicketRequest(**response)


# 12. Valid Kubernetes API group/version should be accepted
def test_ticket_schema_accepts_api_group_version():
    response = {
        **valid_response,
        "api_group_version": "batch/v1beta1",
    }

    ticket = TicketRequest(**response)

    assert ticket.api_group_version == "batch/v1beta1"


# 13. Valid affected resource should be accepted
def test_ticket_schema_accepts_affected_resource():
    response = {
        **valid_response,
        "affected_resource": "CronJob",
    }

    ticket = TicketRequest(**response)

    assert ticket.affected_resource == "CronJob"
