from __future__ import annotations

from collections.abc import AsyncIterator
from dataclasses import dataclass

from fastapi import Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.agents import AgentRegistry
from app.communication import MessageBus
from app.config import Settings, get_settings
from app.digital_twin import DigitalTwinFactory
from app.evaluation import EvaluationService
from app.memory import KnowledgeGraph, LongTermMemory, SharedMemory
from app.models.database import get_db_session
from app.tools import NotificationHub


@dataclass(slots=True)
class AppServices:
    settings: Settings
    bus: MessageBus
    registry: AgentRegistry
    shared_memory: SharedMemory
    long_term_memory: LongTermMemory
    knowledge_graph: KnowledgeGraph
    evaluator: EvaluationService
    notifications: NotificationHub
    digital_twin: DigitalTwinFactory | None = None


def get_services(request: Request) -> AppServices:
    return request.app.state.services


async def get_session() -> AsyncIterator[AsyncSession]:
    async for session in get_db_session():
        yield session


__all__ = ["AppServices", "get_services", "get_session", "get_settings"]
