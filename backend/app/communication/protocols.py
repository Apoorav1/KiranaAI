from __future__ import annotations

from dataclasses import dataclass, field
from uuid import uuid4

from app.communication.messages import EscalationMessage, MessagePriority, TaskStatus


@dataclass(slots=True)
class ConversationContext:
    context_id: str = field(default_factory=lambda: f"ctx-{uuid4().hex[:12]}")
    task_id: str = field(default_factory=lambda: f"task-{uuid4().hex[:12]}")
    reference_task_ids: list[str] = field(default_factory=list)


class ApprovalProtocol:
    @staticmethod
    def create_request(sender: str, approver: str, body: str, context: ConversationContext, metadata: dict | None = None) -> EscalationMessage:
        return EscalationMessage(
            sender=sender,
            recipients=[approver],
            body=body,
            context_id=context.context_id,
            task_id=context.task_id,
            reference_task_ids=context.reference_task_ids,
            metadata=metadata or {},
            priority=MessagePriority.high,
            task_status=TaskStatus.needs_approval,
            escalation_reason="approval_required",
        )
