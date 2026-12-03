from datetime import datetime

from pgvector.sqlalchemy import Vector
from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class DocumentChunk(Base):
    __tablename__ = "document_chunks"

    __table_args__ = (
        CheckConstraint(
            "validity_status IN ('known', 'unknown')",
            name="ck_document_chunks_validity_status",
        ),
        CheckConstraint(
            "validity_status = 'unknown' OR valid_from IS NOT NULL",
            name="ck_document_chunks_valid_from",
        ),
        CheckConstraint(
            "valid_from IS NULL OR valid_until IS NULL "
            "OR valid_until > valid_from",
            name="ck_document_chunks_validity_range",
        ),
        CheckConstraint(
            "version_scope_status IN ('known', 'unknown')",
            name="ck_document_chunks_version_scope_status",
        ),
        Index(
            "ix_document_chunks_temporal_validity",
            "validity_status",
            "valid_from",
            "valid_until",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    revision_id: Mapped[int] = mapped_column(
        ForeignKey("document_revisions.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    chunk_index: Mapped[int] = mapped_column(Integer, nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    section_title: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    # Temporal applicability. valid_until is exclusive.
    validity_status: Mapped[str] = mapped_column(
        String(10),
        nullable=False,
        default="unknown",
    )
    valid_from: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    valid_until: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    # Version applicability. Null bounds are unbounded only when
    # version_scope_status is "known".
    version_scope_status: Mapped[str] = mapped_column(
        String(10),
        nullable=False,
        default="unknown",
    )
    kubernetes_version_min: Mapped[str | None] = mapped_column(
        String(32),
        nullable=True,
    )
    kubernetes_version_max: Mapped[str | None] = mapped_column(
        String(32),
        nullable=True,
    )

    # Initial embedding model proposal: 384 dimensions.
    embedding: Mapped[list[float] | None] = mapped_column(
        Vector(384),
        nullable=True,
    )

    revision: Mapped["DocumentRevision"] = relationship(
        back_populates="chunks",
    )