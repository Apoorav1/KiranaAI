from __future__ import annotations

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.agents import create_default_registry
from app.api import api_router
from app.communication import MessageBus, MessagePersistence
from app.config import get_settings
from app.deps import AppServices
from app.digital_twin import DigitalTwinFactory
from app.digital_twin.agent_factory import AgentFactory
from app.digital_twin.domain_registry import DomainRegistry
from app.digital_twin.entity_factory import EntityFactory
from app.digital_twin.evaluation_factory import EvaluationFactory
from app.digital_twin.event_service import EventService
from app.digital_twin.memory_factory import MemoryFactory
from app.digital_twin.model_router import ModelRouter
from app.digital_twin.ontology import OntologyBuilder
from app.digital_twin.relationship_service import RelationshipService
from app.digital_twin.router import router as digital_twin_router
from app.digital_twin.simulation import SimulationFactory
from app.digital_twin.simulation.plugins.grocery import GROCERY_PLUGINS
from app.digital_twin.state_engine import StateEngine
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

    # ── Digital Twin Factory ──────────────────────────────────────────
    model_router = ModelRouter()
    domain_registry = DomainRegistry()
    domain_registry.load_all()
    ontology_builder = OntologyBuilder(model_router)
    entity_factory = EntityFactory()
    event_service = EventService()
    relationship_service = RelationshipService(knowledge_graph)
    state_engine = StateEngine(event_service)
    memory_factory = MemoryFactory(shared_memory, long_term_memory)
    simulation_factory = SimulationFactory()
    for plugin in GROCERY_PLUGINS:
        simulation_factory.register_plugin("grocery", plugin)
    agent_factory = AgentFactory()
    evaluation_factory = EvaluationFactory(evaluator)

    digital_twin = DigitalTwinFactory(
        domain_registry=domain_registry,
        model_router=model_router,
        ontology_builder=ontology_builder,
        entity_factory=entity_factory,
        relationship_service=relationship_service,
        event_service=event_service,
        state_engine=state_engine,
        memory_factory=memory_factory,
        simulation_factory=simulation_factory,
        agent_factory=agent_factory,
        evaluation_factory=evaluation_factory,
    )

    app.state.services = AppServices(
        settings=settings,
        bus=bus,
        registry=registry,
        shared_memory=shared_memory,
        long_term_memory=long_term_memory,
        knowledge_graph=knowledge_graph,
        evaluator=evaluator,
        notifications=notifications,
        digital_twin=digital_twin,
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
app.include_router(digital_twin_router, prefix=get_settings().api_prefix)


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
