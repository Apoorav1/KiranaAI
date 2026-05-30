from __future__ import annotations

from datetime import datetime, timezone
from enum import IntEnum, StrEnum
from uuid import uuid4

from pydantic import BaseModel, Field


class MessageType(StrEnum):
    direct = "direct"
    broadcast = "broadcast"
    discussion = "discussion"
    debate = "debate"
    escalation = "escalation"


class TaskStatus(StrEnum):
    created = "created"
    in_progress = "in_progress"
    needs_approval = "needs_approval"
    approved = "approved"
    rejected = "rejected"
    completed = "completed"


class MessagePriority(IntEnum):
    urgent = 0
    high = 10
    normal = 20
    low = 30


class AgentMessage(BaseModel):
    message_id: str = Field(default_factory=lambda: f"msg-{uuid4().hex[:12]}")
    context_id: str = Field(default_factory=lambda: f"ctx-{uuid4().hex[:12]}")
    task_id: str | None = None
    reference_task_ids: list[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    sender: str
    recipients: list[str] = Field(default_factory=list)
    body: str
    metadata: dict = Field(default_factory=dict)
    task_status: TaskStatus = TaskStatus.created
    priority: MessagePriority = MessagePriority.normal
    message_type: MessageType = MessageType.direct


class DirectMessage(AgentMessage):
    message_type: MessageType = MessageType.direct


class BroadcastMessage(AgentMessage):
    message_type: MessageType = MessageType.broadcast


class DiscussionMessage(AgentMessage):
    room_id: str = Field(default_factory=lambda: f"room-{uuid4().hex[:10]}")
    message_type: MessageType = MessageType.discussion


class DiscussionRoom(BaseModel):
    room_id: str = Field(default_factory=lambda: f"room-{uuid4().hex[:10]}")
    topic: str
    participants: list[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    messages: list[str] = Field(default_factory=list)


class DebateMessage(AgentMessage):
    stage: str = "proposal"
    session_id: str = Field(default_factory=lambda: f"debate-{uuid4().hex[:10]}")
    message_type: MessageType = MessageType.debate


class EscalationMessage(AgentMessage):
    severity: str = "medium"
    escalation_reason: str = "manual_review"
    message_type: MessageType = MessageType.escalation


class EscalationSession(BaseModel):
    escalation_id: str = Field(default_factory=lambda: f"esc-{uuid4().hex[:10]}")
    owner: str
    approvers: list[str] = Field(default_factory=list)
    reason: str
    severity: str = "medium"
    status: TaskStatus = TaskStatus.needs_approval
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    message_ids: list[str] = Field(default_factory=list)


MESSAGE_MODELS = {
    MessageType.direct: DirectMessage,
    MessageType.broadcast: BroadcastMessage,
    MessageType.discussion: DiscussionMessage,
    MessageType.debate: DebateMessage,
    MessageType.escalation: EscalationMessage,
}


def message_from_payload(payload: dict) -> AgentMessage:
    raw_type = payload.get("message_type", MessageType.direct)
    message_type = raw_type if isinstance(raw_type, MessageType) else MessageType(str(raw_type))
    model = MESSAGE_MODELS[message_type]
    return model.model_validate(payload)
