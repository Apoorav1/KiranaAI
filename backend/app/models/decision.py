from __future__ import annotations

from enum import StrEnum
from uuid import uuid4

from sqlalchemy import JSON, Enum, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.database import Base, TimestampMixin


class DecisionStatus(StrEnum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"
    completed = "completed"


class Decision(TimestampMixin, Base):
    __tablename__ = "decisions"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    decision_type: Mapped[str] = mapped_column(String(64), default="operational")
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text())
    status: Mapped[DecisionStatus] = mapped_column(Enum(DecisionStatus), default=DecisionStatus.pending)
    requested_by_agent: Mapped[str] = mapped_column(String(64))
    approver: Mapped[str | None] = mapped_column(String(64), default=None)
    context_id: Mapped[str] = mapped_column(String(64), index=True)
    rationale: Mapped[str | None] = mapped_column(Text(), default=None)
    payload: Mapped[dict] = mapped_column(JSON(), default=dict)
    outcome: Mapped[dict] = mapped_column(JSON(), default=dict)

    orders = relationship("Order", back_populates="decision")
    evaluations = relationship("EvaluationRecord", back_populates="decision")
