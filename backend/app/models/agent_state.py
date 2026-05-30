from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy import JSON, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.database import Base, TimestampMixin


class AgentStateRecord(TimestampMixin, Base):
    __tablename__ = "agent_states"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    agent_name: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    status: Mapped[str] = mapped_column(String(32), default="idle")
    last_active_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    private_memory: Mapped[dict] = mapped_column(JSON(), default=dict)
    agent_card: Mapped[dict] = mapped_column(JSON(), default=dict)
    metrics: Mapped[dict] = mapped_column(JSON(), default=dict)


class MessageRecord(TimestampMixin, Base):
    __tablename__ = "message_records"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    message_id: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    message_type: Mapped[str] = mapped_column(String(32), index=True)
    sender: Mapped[str] = mapped_column(String(64), index=True)
    recipients: Mapped[list[str]] = mapped_column(JSON(), default=list)
    context_id: Mapped[str] = mapped_column(String(64), index=True)
    task_id: Mapped[str | None] = mapped_column(String(64), default=None)
    priority: Mapped[str] = mapped_column(String(16), default="normal")
    task_status: Mapped[str] = mapped_column(String(32), default="created")
    payload: Mapped[dict] = mapped_column(JSON(), default=dict)
