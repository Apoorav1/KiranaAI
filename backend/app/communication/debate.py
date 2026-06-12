from __future__ import annotations

from enum import StrEnum
from uuid import uuid4

from pydantic import BaseModel, Field

from app.communication.bus import MessageBus
from app.communication.messages import DebateMessage, MessagePriority, TaskStatus


class DebateStage(StrEnum):
    proposal = "proposal"
    challenge = "challenge"
    counter = "counter"
    risk = "risk"
    consensus = "consensus"
    approval = "approval"


class DebateSession(BaseModel):
    session_id: str = Field(default_factory=lambda: f"debate-{uuid4().hex[:10]}")
    topic: str
    participants: list[str]
    stage: DebateStage = DebateStage.proposal
    transcript: list[dict] = Field(default_factory=list)
    approved: bool | None = None


class DebateManager:
    def __init__(self, bus: MessageBus):
        self._bus = bus
        self._sessions: dict[str, DebateSession] = {}

    async def start(self, topic: str, participants: list[str], sender: str, body: str) -> DebateSession:
        session = DebateSession(topic=topic, participants=participants)
        self._sessions[session.session_id] = session
        await self._emit(session, sender, body)
        return session

    def get(self, session_id: str) -> DebateSession | None:
        return self._sessions.get(session_id)

    def list(self) -> list[DebateSession]:
        return list(self._sessions.values())

    async def advance(self, session_id: str, sender: str, body: str) -> DebateSession:
        session = self._sessions[session_id]
        stage_order = list(DebateStage)
        current_index = stage_order.index(session.stage)
        session.stage = stage_order[min(current_index + 1, len(stage_order) - 1)]
        await self._emit(session, sender, body)
        if session.stage == DebateStage.approval:
            session.approved = True
        return session

    async def _emit(self, session: DebateSession, sender: str, body: str) -> None:
        session.transcript.append({"stage": session.stage.value, "sender": sender, "body": body})
        await self._bus.publish(
            DebateMessage(
                sender=sender,
                recipients=session.participants,
                body=body,
                stage=session.stage.value,
                session_id=session.session_id,
                metadata={"topic": session.topic},
                priority=MessagePriority.high,
                task_status=TaskStatus.in_progress,
            )
        )
