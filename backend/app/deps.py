from __future__ import annotations

from collections.abc import AsyncIterator
from dataclasses import dataclass
from typing import TYPE_CHECKING

from fastapi import Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import Settings, get_settings

if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio import async_sessionmaker

    from app.agents.registry import AgentRegistry
    from app.communication.bus import MessageBus
    from app.communication.debate import DebateManager
    from app.connectors import ConnectorService
    from app.digital_twin import DigitalTwinFactory
    from app.evaluation import EvaluationService
    from app.memory import KnowledgeGraph, LongTermMemory, SharedMemory
    from app.tools import NotificationHub


@dataclass(slots=True)
class AppServices:
    settings: Settings
    digital_twin: DigitalTwinFactory
    bus: MessageBus
    registry: AgentRegistry
    shared_memory: SharedMemory
    long_term_memory: LongTermMemory
    knowledge_graph: KnowledgeGraph
    evaluator: EvaluationService
    notifications: NotificationHub
    session_factory: async_sessionmaker
    debates: DebateManager
    connectors: ConnectorService


def get_services(request: Request) -> AppServices:
    return request.app.state.services


async def get_session() -> AsyncIterator[AsyncSession]:
    from app.models.database import get_db_session

    async for session in get_db_session():
        yield session


__all__ = ["AppServices", "get_services", "get_session", "get_settings"]
