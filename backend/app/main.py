from __future__ import annotations

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api import api_router
from app.config import get_settings
from app.deps import AppServices
from app.digital_twin import DigitalTwinFactory
from app.digital_twin.domain_registry import DomainRegistry
from app.digital_twin.event_service import EventService
from app.digital_twin.ingestion import InMemoryIngestionSink, IngestionFramework
from app.digital_twin.ontology import OntologyBuilder
from app.digital_twin.state_engine import StateEngine

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()

    # Sprint 0 foundation: domain contracts, ingestion, events, and state only.
    domain_registry = DomainRegistry()
    domain_registry.load_all()
    ontology_builder = OntologyBuilder()
    event_service = EventService()
    state_engine = StateEngine()
    ingestion = IngestionFramework(event_service=event_service, sink=InMemoryIngestionSink())

    digital_twin = DigitalTwinFactory(
        domain_registry=domain_registry,
        ontology_builder=ontology_builder,
        ingestion_framework=ingestion,
        event_service=event_service,
        state_engine=state_engine,
    )

    app.state.services = AppServices(
        settings=settings,
        digital_twin=digital_twin,
    )
    logger.info("KiranaAI backend started")
    try:
        yield
    finally:
        logger.info("KiranaAI backend stopped")


app = FastAPI(title="KiranaAI Backend", version="0.1.0", lifespan=lifespan)
app.include_router(api_router, prefix=get_settings().api_prefix)


@app.get("/")
async def root() -> dict:
    return {"service": "KiranaAI Backend", "status": "ok"}


@app.get("/.well-known/agent-card.json")
async def agent_card() -> dict:
    return {
        "name": "kiranaai-digital-twin-foundation",
        "description": "Sprint 0 foundation service",
        "version": "0.1.0",
        "capabilities": [
            "domain_models",
            "event_framework",
            "ingestion_framework",
            "state_engine",
        ],
    }
