from __future__ import annotations

import asyncio
import logging
from collections import defaultdict
from typing import Awaitable, Callable

from sqlalchemy import select
from sqlalchemy.ext.asyncio import async_sessionmaker

from app.communication.messages import (
    AgentMessage,
    BroadcastMessage,
    DirectMessage,
    DiscussionMessage,
    DiscussionRoom,
    EscalationMessage,
    EscalationSession,
    MessagePriority,
    TaskStatus,
    message_from_payload,
)
from app.models.agent_state import MessageRecord

logger = logging.getLogger(__name__)
Listener = Callable[[dict], Awaitable[None]]


class MessagePersistence:
    def __init__(self, session_factory: async_sessionmaker):
        self._session_factory = session_factory

    async def save(self, message: AgentMessage) -> None:
        async with self._session_factory() as session:
            session.add(
                MessageRecord(
                    message_id=message.message_id,
                    message_type=message.message_type.value,
                    sender=message.sender,
                    recipients=message.recipients,
                    context_id=message.context_id,
                    task_id=message.task_id,
                    priority=message.priority.name,
                    task_status=message.task_status.value,
                    payload=message.model_dump(mode="json"),
                )
            )
            await session.commit()

    async def history(self, agent_name: str | None = None, limit: int = 100) -> list[AgentMessage]:
        async with self._session_factory() as session:
            stmt = select(MessageRecord).order_by(MessageRecord.created_at.desc())
            if agent_name is None:
                stmt = stmt.limit(limit)
            rows = (await session.execute(stmt)).scalars().all()
        if agent_name:
            # JSON list containment is dialect-specific; filter recipients in Python.
            rows = [row for row in rows if row.sender == agent_name or agent_name in (row.recipients or [])][:limit]
        return [message_from_payload(row.payload) for row in rows]


class MessageBus:
    def __init__(self, persistence: MessagePersistence):
        self._persistence = persistence
        self._registered_agents: set[str] = set()
        self._agent_queues: dict[str, asyncio.Queue[AgentMessage]] = defaultdict(asyncio.Queue)
        self._queue: asyncio.PriorityQueue[tuple[int, int, AgentMessage]] = asyncio.PriorityQueue()
        self._listeners: list[Listener] = []
        self._discussion_rooms: dict[str, DiscussionRoom] = {}
        self._escalations: dict[str, EscalationSession] = {}
        self._counter = 0
        self._dispatcher_task: asyncio.Task | None = None

    def register_agent(self, agent_name: str) -> asyncio.Queue[AgentMessage]:
        self._registered_agents.add(agent_name)
        return self._agent_queues[agent_name]

    def add_listener(self, listener: Listener) -> None:
        self._listeners.append(listener)

    async def start(self) -> None:
        if self._dispatcher_task is None or self._dispatcher_task.done():
            self._dispatcher_task = asyncio.create_task(self._dispatch_loop(), name="message-bus-dispatcher")

    async def stop(self) -> None:
        if self._dispatcher_task:
            self._dispatcher_task.cancel()
            try:
                await self._dispatcher_task
            except asyncio.CancelledError:
                logger.debug("Message bus dispatcher stopped")

    async def publish(self, message: AgentMessage) -> AgentMessage:
        await self._persistence.save(message)
        self._counter += 1
        await self._queue.put((int(message.priority), self._counter, message))
        return message

    async def send_direct(self, sender: str, recipient: str, body: str, metadata: dict | None = None) -> DirectMessage:
        return await self.publish(DirectMessage(sender=sender, recipients=[recipient], body=body, metadata=metadata or {}))

    async def broadcast(self, sender: str, body: str, metadata: dict | None = None, priority: MessagePriority = MessagePriority.normal) -> BroadcastMessage:
        return await self.publish(BroadcastMessage(sender=sender, body=body, metadata=metadata or {}, priority=priority))

    async def create_discussion_room(self, topic: str, participants: list[str]) -> DiscussionRoom:
        room = DiscussionRoom(topic=topic, participants=participants)
        self._discussion_rooms[room.room_id] = room
        return room

    async def post_discussion(self, room_id: str, sender: str, body: str, metadata: dict | None = None) -> DiscussionMessage:
        room = self._discussion_rooms[room_id]
        message = DiscussionMessage(sender=sender, recipients=room.participants, body=body, room_id=room_id, metadata=metadata or {})
        room.messages.append(message.message_id)
        return await self.publish(message)

    async def escalate(self, sender: str, recipient: str, body: str, metadata: dict | None = None) -> EscalationMessage:
        session = EscalationSession(owner=sender, approvers=[recipient], reason=(metadata or {}).get("reason", "manual_review"))
        self._escalations[session.escalation_id] = session
        message = EscalationMessage(
            sender=sender,
            recipients=[recipient],
            body=body,
            metadata={**(metadata or {}), "escalation_id": session.escalation_id},
            priority=MessagePriority.urgent,
            task_status=TaskStatus.needs_approval,
        )
        session.message_ids.append(message.message_id)
        return await self.publish(message)

    async def history(self, agent_name: str | None = None, limit: int = 100) -> list[AgentMessage]:
        return await self._persistence.history(agent_name=agent_name, limit=limit)

    async def _dispatch_loop(self) -> None:
        while True:
            _, _, message = await self._queue.get()
            recipients = message.recipients or sorted(self._registered_agents - {message.sender})
            for recipient in recipients:
                if recipient in self._registered_agents:
                    await self._agent_queues[recipient].put(message)
            event = {
                "event": "agent_message",
                "message": message.model_dump(mode="json"),
                "discussion_rooms": {room_id: room.model_dump(mode="json") for room_id, room in self._discussion_rooms.items()},
                "escalations": {session_id: session.model_dump(mode="json") for session_id, session in self._escalations.items()},
            }
            for listener in self._listeners:
                await listener(event)
            self._queue.task_done()
