from __future__ import annotations

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.agents import create_default_registry
from app.api import api_router
from app.communication import MessageBus, MessagePersistence
from app.config import get_settings
from app.deps import AppServices
from app.evaluation import EvaluationService
from app.memory import KnowledgeGraph, LongTermMemory, SharedMemory
from app.models import AsyncSessionLocal, close_db, init_db
from app.tools import NotificationHub

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    await init_db()
    notifications = NotificationHub()
    persistence = MessagePersistence(AsyncSessionLocal)
    bus = MessageBus(persistence)
    bus.add_listener(notifications.publish)
    shared_memory = SharedMemory(settings.redis_url)
    long_term_memory = LongTermMemory(settings.qdrant_url, settings.qdrant_collection)
    knowledge_graph = KnowledgeGraph(settings.neo4j_uri, settings.neo4j_username, settings.neo4j_password)
    evaluator = EvaluationService(settings.evaluation_threshold, AsyncSessionLocal)
    registry = create_default_registry(bus, shared_memory, long_term_memory, evaluator, AsyncSessionLocal)
    app.state.services = AppServices(
        settings=settings,
        bus=bus,
        registry=registry,
        shared_memory=shared_memory,
        long_term_memory=long_term_memory,
        knowledge_graph=knowledge_graph,
        evaluator=evaluator,
        notifications=notifications,
    )
    await bus.start()
    logger.info("KiranaAI backend started")
    try:
        yield
    finally:
        await bus.stop()
        await shared_memory.close()
        await knowledge_graph.close()
        await close_db()
        logger.info("KiranaAI backend stopped")


app = FastAPI(title="KiranaAI Backend", version="0.1.0", lifespan=lifespan)
app.include_router(api_router, prefix=get_settings().api_prefix)


@app.get("/")
async def root() -> dict:
    return {"service": "KiranaAI Backend", "status": "ok"}


@app.get("/.well-known/agent-card.json")
async def agent_card() -> dict:
    services = app.state.services
    store_manager = services.registry.get("store_manager")
    return {
        **store_manager.agent_card.model_dump(mode="json"),
        "registry": services.registry.cards(),
    }
