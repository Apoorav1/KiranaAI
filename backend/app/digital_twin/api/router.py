"""API router for Digital Twin Factory and Model Router endpoints."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException

from app.digital_twin.models import (
    DomainConfig,
    ModelProvider,
    RiskLevel,
    RoutingDecision,
    SimulationConfig,
    TwinEvent,
)

digital_twin_router = APIRouter(prefix="/digital-twin", tags=["digital-twin"])
model_router_api = APIRouter(prefix="/model-router", tags=["model-router"])


# ── Domain endpoints ────────────────────────────────────────────────────

@digital_twin_router.get("/domains")
async def list_domains() -> list[dict[str, Any]]:
    """List all registered domains."""
    # TODO: inject DomainRegistry via dependency
    return [{"domain": "grocery", "status": "available"}]


@digital_twin_router.get("/domains/{domain_name}")
async def get_domain(domain_name: str) -> dict[str, Any]:
    """Get details for a specific domain."""
    # TODO: inject DomainRegistry
    if domain_name != "grocery":
        raise HTTPException(status_code=404, detail=f"Domain '{domain_name}' not found")
    return {"domain": domain_name, "status": "available"}


@digital_twin_router.post("/domains/{domain_name}/bootstrap")
async def bootstrap_domain(domain_name: str) -> dict[str, Any]:
    """Bootstrap a full digital twin for a domain."""
    # TODO: inject DigitalTwinFactory and run bootstrap pipeline
    return {"domain": domain_name, "status": "bootstrap_started"}


# ── Entity endpoints ────────────────────────────────────────────────────

@digital_twin_router.get("/entities")
async def list_entities(entity_type: str | None = None) -> list[dict[str, Any]]:
    """List all twin entities, optionally filtered by type."""
    # TODO: inject EntityFactory
    return []


@digital_twin_router.post("/entities")
async def create_entity(
    entity_type: str,
    domain: str,
    state: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Create a new twin entity."""
    # TODO: inject EntityFactory
    return {"entity_type": entity_type, "domain": domain, "status": "created"}


@digital_twin_router.get("/entities/{entity_id}")
async def get_entity(entity_id: str) -> dict[str, Any]:
    """Get a specific twin entity by ID."""
    # TODO: inject EntityFactory
    raise HTTPException(status_code=404, detail="Entity not found")


@digital_twin_router.get("/entities/{entity_id}/history")
async def get_entity_history(entity_id: str) -> list[dict[str, Any]]:
    """Get the state history for a twin entity."""
    # TODO: inject StateEngine
    return []


@digital_twin_router.get("/entities/{entity_id}/relationships")
async def get_entity_relationships(entity_id: str) -> list[dict[str, Any]]:
    """Get relationships for a twin entity."""
    # TODO: inject RelationshipService
    return []


# ── Event endpoints ─────────────────────────────────────────────────────

@digital_twin_router.get("/events")
async def list_events(
    entity_id: str | None = None,
    event_type: str | None = None,
    limit: int = 100,
) -> list[dict[str, Any]]:
    """Query the twin event log."""
    # TODO: inject EventService
    return []


@digital_twin_router.post("/events")
async def emit_event(event: TwinEvent) -> dict[str, Any]:
    """Emit a new twin event."""
    # TODO: inject EventService
    return {"event_id": event.event_id, "status": "emitted"}


# ── Simulation endpoints ────────────────────────────────────────────────

@digital_twin_router.get("/simulations")
async def list_simulations(domain: str | None = None) -> list[dict[str, str]]:
    """List available simulation plugins."""
    # TODO: inject SimulationFactory
    return []


@digital_twin_router.post("/simulations")
async def run_simulation(config: SimulationConfig) -> dict[str, Any]:
    """Run a simulation."""
    # TODO: inject SimulationFactory
    return {"simulation_type": config.simulation_type, "status": "started"}


@digital_twin_router.get("/simulations/{run_id}")
async def get_simulation_result(run_id: str) -> dict[str, Any]:
    """Get the result of a simulation run."""
    # TODO: inject SimulationFactory
    raise HTTPException(status_code=404, detail="Simulation run not found")


# ── Health ──────────────────────────────────────────────────────────────

@digital_twin_router.get("/health")
async def digital_twin_health() -> dict[str, str]:
    """Health check for digital twin services."""
    return {"status": "ok", "module": "digital_twin"}


# ── Data Loader endpoints ──────────────────────────────────────────────

@digital_twin_router.get("/data/datasets")
async def list_datasets() -> list[dict[str, str]]:
    """List available datasets in the Data/ folder."""
    from app.digital_twin.data_loader.loader import DataLoader, _DATA_DIR
    # Quick check without full factory wiring
    datasets = []
    for name, info in {
        "GroceryDataset.csv": "Product catalog with category, price, rating, descriptions (~5K products)",
        "RetailTransactions_data_Kaggle.csv": "Retail transactions with customer, product, cost, promotions (~10M rows)",
    }.items():
        path = _DATA_DIR / name
        datasets.append({
            "name": name,
            "description": info,
            "exists": str(path.exists()),
            "size_mb": f"{path.stat().st_size / (1024*1024):.1f}" if path.exists() else "0",
        })
    return datasets


# ── Model Router endpoints ─────────────────────────────────────────────

@model_router_api.post("/route")
async def route_task(
    task_type: str,
    risk_level: RiskLevel = RiskLevel.LOW,
) -> dict[str, Any]:
    """Route a task to the appropriate model provider."""
    # TODO: inject ModelRouter
    return {"task_type": task_type, "provider": "ollama", "status": "stub"}


@model_router_api.get("/decisions")
async def list_routing_decisions() -> list[dict[str, Any]]:
    """List recent routing decisions (audit log)."""
    # TODO: inject ModelRouter
    return []


@model_router_api.get("/rules")
async def list_routing_rules() -> list[dict[str, Any]]:
    """List configured routing rules."""
    # TODO: inject ModelRouter
    return []
