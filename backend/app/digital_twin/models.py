"""Shared Pydantic models for the Digital Twin Factory."""

from __future__ import annotations

from datetime import datetime, timezone
from enum import StrEnum
from typing import Any

from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# Model Routing
# ---------------------------------------------------------------------------

class ModelProvider(StrEnum):
    """Backend model providers available for routing."""

    OLLAMA = "ollama"
    CODEX = "codex"
    OPUS = "opus"


class ModelCapability(StrEnum):
    """Capabilities a model can provide."""

    LOCAL_REASONING = "local_reasoning"
    SEMANTIC_TAGGING = "semantic_tagging"
    CONTEXT_COMPRESSION = "context_compression"
    CODE_GENERATION = "code_generation"
    MVP_SCAFFOLDING = "mvp_scaffolding"
    PRODUCTION_CODE = "production_code"
    ARCHITECTURE_REVIEW = "architecture_review"
    SECURITY_REVIEW = "security_review"
    DEEP_REASONING = "deep_reasoning"


class RiskLevel(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class RoutingDecision(BaseModel):
    """Result of the Model Router deciding which provider to use."""

    task_type: str
    selected_provider: ModelProvider
    reason: str
    risk_level: RiskLevel = RiskLevel.LOW
    fallback_providers: list[ModelProvider] = Field(default_factory=list)
    estimated_cost: float | None = None
    estimated_latency_ms: int | None = None
    decided_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


# ---------------------------------------------------------------------------
# Domain & Ontology
# ---------------------------------------------------------------------------

class DomainConfig(BaseModel):
    """Configuration loaded from a domain YAML file."""

    schema_version: int = 1
    domain: str
    description: str = ""
    entities: list[str] = Field(default_factory=list)
    relationships: list[str] = Field(default_factory=list)
    events: list[str] = Field(default_factory=list)
    agents: list[str] = Field(default_factory=list)
    simulations: list[str] = Field(default_factory=list)
    metrics: list[str] = Field(default_factory=list)


class OntologyEntity(BaseModel):
    """An entity discovered or defined by the Ontology Builder."""

    name: str
    description: str = ""
    attributes: dict[str, str] = Field(default_factory=dict)
    validation_rules: list[str] = Field(default_factory=list)


class OntologyRelationship(BaseModel):
    """A relationship between two ontology entities."""

    name: str
    source_entity: str
    target_entity: str
    description: str = ""
    cardinality: str = "many_to_many"


class OntologyEvent(BaseModel):
    """An event type in the ontology."""

    name: str
    entity: str
    description: str = ""
    payload_schema: dict[str, str] = Field(default_factory=dict)


class Ontology(BaseModel):
    """Complete ontology for a domain."""

    domain: str
    entities: list[OntologyEntity] = Field(default_factory=list)
    relationships: list[OntologyRelationship] = Field(default_factory=list)
    events: list[OntologyEvent] = Field(default_factory=list)
    version: int = 1


# ---------------------------------------------------------------------------
# Twin Entities
# ---------------------------------------------------------------------------

class TwinEntityState(BaseModel):
    """A snapshot of a TwinEntity's state at a point in time."""

    entity_id: str
    entity_type: str
    domain: str
    state: dict[str, Any] = Field(default_factory=dict)
    metadata: dict[str, Any] = Field(default_factory=dict)
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


# ---------------------------------------------------------------------------
# Events
# ---------------------------------------------------------------------------

class TwinEvent(BaseModel):
    """An event that represents a state change in the digital twin."""

    event_id: str
    event_type: str
    entity_id: str
    entity_type: str
    domain: str
    payload: dict[str, Any] = Field(default_factory=dict)
    occurred_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    source: str = ""
    correlation_id: str | None = None
    causation_id: str | None = None
    version: int = 1


# ---------------------------------------------------------------------------
# Simulation
# ---------------------------------------------------------------------------

class SimulationConfig(BaseModel):
    """Configuration for running a simulation."""

    simulation_type: str
    domain: str
    parameters: dict[str, Any] = Field(default_factory=dict)
    duration_steps: int = 10
    description: str = ""


class SimulationResult(BaseModel):
    """Result of a simulation run."""

    run_id: str
    simulation_type: str
    domain: str
    status: str = "completed"
    steps: list[dict[str, Any]] = Field(default_factory=list)
    summary: dict[str, Any] = Field(default_factory=dict)
    started_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    completed_at: datetime | None = None
