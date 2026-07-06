from __future__ import annotations

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.agents.registry import create_default_registry
from app.api import api_router
from app.api.websocket import router as websocket_router
from app.communication.bus import MessageBus, MessagePersistence
from app.communication.debate import DebateManager
from app.config import get_settings
from app.connectors import ConnectorService, seed_demo_connectors
from app.deps import AppServices
from app.digital_twin import DigitalTwinFactory
from app.digital_twin.domain_registry import DomainRegistry
from app.digital_twin.event_service import EventService
from app.digital_twin.ingestion import InMemoryIngestionSink, IngestionFramework
from app.digital_twin.ontology import OntologyBuilder
from app.digital_twin.state_engine import StateEngine, register_default_reducers
from app.evaluation import EvaluationService
from app.graph_sync import sync_catalog_to_graph
from app.memory import KnowledgeGraph, LongTermMemory, SharedMemory
from app.models.database import AsyncSessionLocal, close_db, init_db
from app.seed import seed_demo_data
from app.tools import NotificationHub

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()

    await init_db()
    await seed_demo_data(AsyncSessionLocal, settings)

    # Digital twin foundation (Sprint 0).
    domain_registry = DomainRegistry()
    domain_registry.load_all()
    ontology_builder = OntologyBuilder()
    event_service = EventService()
    state_engine = StateEngine()
    register_default_reducers(state_engine)
    event_service.subscribe("*", state_engine.apply_event)
    ingestion = IngestionFramework(event_service=event_service, sink=InMemoryIngestionSink())
    connectors = ConnectorService(event_service=event_service, store_id=settings.default_store_id)
    await seed_demo_connectors(connectors)

    digital_twin = DigitalTwinFactory(
        domain_registry=domain_registry,
        ontology_builder=ontology_builder,
        ingestion_framework=ingestion,
        event_service=event_service,
        state_engine=state_engine,
    )

    # Agent runtime (Sprint 1).
    notifications = NotificationHub()
    shared_memory = SharedMemory(settings.redis_url)
    long_term_memory = LongTermMemory(settings.qdrant_url, settings.qdrant_collection)
    knowledge_graph = KnowledgeGraph(settings.neo4j_uri, settings.neo4j_username, settings.neo4j_password)
    evaluator = EvaluationService(settings.evaluation_threshold, AsyncSessionLocal)
    bus = MessageBus(MessagePersistence(AsyncSessionLocal))
    bus.add_listener(notifications.publish)
    registry = create_default_registry(bus, shared_memory, long_term_memory, evaluator, AsyncSessionLocal)
    debates = DebateManager(bus)
    await bus.start()
    await sync_catalog_to_graph(AsyncSessionLocal, knowledge_graph)

    app.state.services = AppServices(
        settings=settings,
        digital_twin=digital_twin,
        bus=bus,
        registry=registry,
        shared_memory=shared_memory,
        long_term_memory=long_term_memory,
        knowledge_graph=knowledge_graph,
        evaluator=evaluator,
        notifications=notifications,
        session_factory=AsyncSessionLocal,
        debates=debates,
        connectors=connectors,
    )
    logger.info("KiranaAI backend started with %d agents", len(registry.list()))
    try:
        yield
    finally:
        await bus.stop()
        await shared_memory.close()
        await knowledge_graph.close()
        await close_db()
        logger.info("KiranaAI backend stopped")


app = FastAPI(title="KiranaAI Backend", version="0.2.0", lifespan=lifespan)
app.include_router(api_router, prefix=get_settings().api_prefix)
app.include_router(websocket_router)


@app.get("/")
async def root() -> dict:
    return {"service": "KiranaAI Backend", "status": "ok"}


@app.get("/.well-known/agent-card.json")
async def agent_card() -> dict:
    return {
        "name": "kiranaai-core-runtime",
        "description": "Sprint 1 core agent runtime over the digital twin foundation",
        "version": "0.2.0",
        "capabilities": [
            "domain_models",
            "event_framework",
            "ingestion_framework",
            "state_engine",
            "agent_runtime",
            "communication_bus",
            "memory_foundation",
        ],
    }
