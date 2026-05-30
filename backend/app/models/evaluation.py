from __future__ import annotations

from uuid import uuid4

from sqlalchemy import Boolean, Float, ForeignKey, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.database import Base, TimestampMixin


class EvaluationRecord(TimestampMixin, Base):
    __tablename__ = "evaluation_records"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    agent_name: Mapped[str] = mapped_column(String(64), index=True)
    decision_id: Mapped[str | None] = mapped_column(ForeignKey("decisions.id"), default=None)
    total_score: Mapped[float] = mapped_column(Float(), default=0.0)
    threshold_passed: Mapped[bool] = mapped_column(Boolean(), default=False)
    retrospective_required: Mapped[bool] = mapped_column(Boolean(), default=False)
    level_scores: Mapped[dict] = mapped_column(JSON(), default=dict)
    details: Mapped[dict] = mapped_column(JSON(), default=dict)

    decision = relationship("Decision", back_populates="evaluations")
