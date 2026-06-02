"""TwinEntity — generic runtime entity for a digital twin."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class TwinEntity(BaseModel):
    """A runtime digital twin entity.

    Every entity supports: id, type, domain, state, metadata,
    history, relationships, and events — as specified by the architecture.
    State is stored as a generic dict, validated against the ontology schema.
    """

    id: str = Field(default_factory=lambda: str(uuid4()))
    entity_type: str
    domain: str
    state: dict[str, Any] = Field(default_factory=dict)
    metadata: dict[str, Any] = Field(default_factory=dict)
    history: list[dict[str, Any]] = Field(default_factory=list)
    relationships: list[dict[str, Any]] = Field(default_factory=list)
    events: list[str] = Field(default_factory=list)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    def update_state(self, updates: dict[str, Any]) -> dict[str, Any]:
        """Apply state updates, recording the previous state in history."""
        snapshot = {
            "state": dict(self.state),
            "timestamp": self.updated_at.isoformat(),
        }
        self.history.append(snapshot)
        self.state.update(updates)
        self.updated_at = datetime.now(timezone.utc)
        return self.state

    def add_relationship(
        self, target_id: str, relationship_type: str, properties: dict[str, Any] | None = None
    ) -> None:
        """Record a relationship to another entity."""
        self.relationships.append({
            "target_id": target_id,
            "type": relationship_type,
            "properties": properties or {},
        })

    def record_event(self, event_id: str) -> None:
        """Record that an event affected this entity."""
        self.events.append(event_id)

    def state_at(self, index: int) -> dict[str, Any]:
        """Return a historical state snapshot by index, or current state."""
        if 0 <= index < len(self.history):
            return self.history[index]["state"]
        return dict(self.state)
