from __future__ import annotations

from dataclasses import dataclass

import pytest
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

import app.models  # noqa: F401  (registers all tables on Base.metadata)
from app.agents.registry import AgentRegistry, create_default_registry
from app.communication.bus import MessageBus, MessagePersistence
from app.evaluation import EvaluationService
from app.memory import LongTermMemory, SharedMemory
from app.models.database import Base


@pytest.fixture
async def session_factory(tmp_path):
    engine = create_async_engine(f"sqlite+aiosqlite:///{(tmp_path / 'unit.db').as_posix()}")
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    factory = async_sessionmaker(engine, expire_on_commit=False, autoflush=False)
    yield factory
    await engine.dispose()


@dataclass
class AgentRuntime:
    bus: MessageBus
    shared_memory: SharedMemory
    long_term_memory: LongTermMemory
    evaluator: EvaluationService
    registry: AgentRegistry


@pytest.fixture
async def runtime(session_factory) -> AgentRuntime:
    bus = MessageBus(MessagePersistence(session_factory))
    shared_memory = SharedMemory("redis://localhost:63990/0")
    long_term_memory = LongTermMemory("http://localhost:63330", "kirana_test_memory")
    evaluator = EvaluationService(0.5, session_factory)
    registry = create_default_registry(bus, shared_memory, long_term_memory, evaluator, session_factory)
    return AgentRuntime(
        bus=bus,
        shared_memory=shared_memory,
        long_term_memory=long_term_memory,
        evaluator=evaluator,
        registry=registry,
    )
