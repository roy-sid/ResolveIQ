
from pydantic import AwareDatetime, BaseModel, ConfigDict, Field


class TicketRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=5, max_length=150)
    description: str = Field(min_length=10, max_length=5000)

    cluster_version: str = Field(
        min_length=3,
        max_length=32,
        pattern=r"^v?\d+\.\d+(?:\.\d+)?$",
    )

    incident_at: AwareDatetime

    api_group_version: str | None = Field(
        default=None,
        min_length=1,
        max_length=100,
    )

    affected_resource: str | None = Field(
        default=None,
        min_length=1,
        max_length=100,
    )

    affected_endpoint: str | None = Field(
        default=None,
        max_length=255,
    )

    http_status_code: int | None = Field(
        default=None,
        ge=100,
        le=599,
    )

    environment: str | None = Field(
        default=None,
        max_length=50,
    )

    additional_context: str | None = Field(
        default=None,
        max_length=500,
    )
