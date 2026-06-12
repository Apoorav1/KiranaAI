"""API router for Sprint 0 Digital Twin foundation endpoints."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel

from app.deps import AppServices
from app.digital_twin.domain import Event

digital_twin_router = APIRouter(prefix="/digital-twin", tags=["digital-twin"])
model_router_api = APIRouter(prefix="/model-router", tags=["model-router"])


class IngestionRecordRequest(BaseModel):
    """Request body for in-memory ingestion source registration."""

    source_name: str
    records: list[dict[str, Any]]


def _services(request: Request) -> AppServices:
    return request.app.state.services


# ── Domain endpoints ────────────────────────────────────────────────────

@digital_twin_router.get("/domains")
async def list_domains(request: Request) -> list[dict[str, Any]]:
    """List all registered domains."""
    services = _services(request)
    domains = services.digital_twin.domain_registry.list_domains()
    return [domain.model_dump(mode="json") for domain in domains]


@digital_twin_router.get("/domains/{domain_name}")
async def get_domain(domain_name: str, request: Request) -> dict[str, Any]:
    """Get details for a specific domain."""
    services = _services(request)
    domain = services.digital_twin.domain_registry.get_domain(domain_name)
    if domain is None:
        raise HTTPException(status_code=404, detail=f"Domain '{domain_name}' not found")
    return domain.model_dump(mode="json")


@digital_twin_router.post("/domains/{domain_name}/bootstrap")
async def bootstrap_domain(domain_name: str, request: Request) -> dict[str, Any]:
    """Bootstrap the configured foundation for a domain."""
    services = _services(request)
    try:
        return await services.digital_twin.bootstrap_domain(domain_name)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


# ── Ingestion endpoints ─────────────────────────────────────────────────

@digital_twin_router.get("/ingestion/sources")
async def list_ingestion_sources(request: Request) -> dict[str, list[str]]:
    """List currently registered ingestion sources."""
    services = _services(request)
    return {"sources": services.digital_twin.ingestion_framework.list_sources()}


@digital_twin_router.post("/ingestion/sources")
async def register_ingestion_source(body: IngestionRecordRequest, request: Request) -> dict[str, str]:
    """Register an in-memory source for foundation testing."""
    from app.digital_twin.ingestion import InMemoryIngestionSource

    services = _services(request)
    source = InMemoryIngestionSource(name=body.source_name, records=body.records)
    services.digital_twin.ingestion_framework.register_source(source)
    return {"source": body.source_name, "status": "registered"}


@digital_twin_router.post("/ingestion/sources/{source_name}/ingest")
async def ingest_source(source_name: str, request: Request) -> dict[str, int]:
    """Ingest source records using a default identity parser."""
    services = _services(request)

    def _parse(raw_record: dict[str, Any]) -> Event:
        required = ["store_id", "event_type", "entity_type", "entity_id"]
        for field in required:
            if field not in raw_record:
                raise ValueError(f"Missing required field '{field}' in ingestion record")
        return Event(
            store_id=str(raw_record["store_id"]),
            event_type=str(raw_record["event_type"]),
            entity_type=str(raw_record["entity_type"]),
            entity_id=str(raw_record["entity_id"]),
            payload=raw_record.get("payload", {}),
            source=str(raw_record.get("source", "ingestion")),
            idempotency_key=raw_record.get("idempotency_key"),
        )

    try:
        emitted = await services.digital_twin.ingestion_framework.ingest(source_name, _parse)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"emitted": emitted}


# ── Event endpoints ─────────────────────────────────────────────────────

@digital_twin_router.get("/events")
async def list_events(
    request: Request,
    entity_id: str | None = None,
    event_type: str | None = None,
    limit: int = 100,
) -> list[dict[str, Any]]:
    """Query the twin event log."""
    services = _services(request)
    events = services.digital_twin.event_service.get_events(
        entity_id=entity_id,
        event_type=event_type,
        limit=limit,
    )
    return [event.model_dump(mode="json") for event in events]


@digital_twin_router.post("/events")
async def emit_event(event: Event, request: Request) -> dict[str, Any]:
    """Emit a new twin event."""
    services = _services(request)
    emitted = await services.digital_twin.event_service.publish(event)
    return {"event_id": event.event_id, "emitted": emitted}


# ── State endpoints ─────────────────────────────────────────────────────

@digital_twin_router.get("/state")
async def get_state(request: Request) -> dict[str, Any]:
    """Return the current in-memory digital twin state snapshot."""
    services = _services(request)
    state = services.digital_twin.state_engine.get_state()
    return state.model_dump(mode="json")


# ── Health ──────────────────────────────────────────────────────────────

@digital_twin_router.get("/health")
async def digital_twin_health() -> dict[str, str]:
    """Health check for digital twin services."""
    return {"status": "ok", "module": "digital_twin"}

# ── Model Router endpoints ─────────────────────────────────────────────

@model_router_api.get("/health")
async def model_router_health() -> dict[str, str]:
    """Placeholder endpoint for future model-router wiring."""
    return {"status": "not_configured", "module": "model_router"}
