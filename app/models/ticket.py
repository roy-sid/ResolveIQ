from datetime import datetime

from sqlalchemy import DateTime, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Ticket(Base):
    __tablename__ = "tickets"

    id: Mapped[int] = mapped_column(primary_key=True)

    title: Mapped[str] = mapped_column(String(150), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)

    cluster_version: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
    )

    incident_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    api_group_version: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )
    affected_resource: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )
    affected_endpoint: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )
    http_status_code: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )
    environment: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )
    additional_context: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="received",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )