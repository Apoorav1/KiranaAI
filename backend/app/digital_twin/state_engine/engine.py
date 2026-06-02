"""State Engine — maintains current, historical, projected, and simulation state."""

from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from typing import Any

from app.digital_twin.entity_factory.twin_entity import TwinEntity
from app.digital_twin.event_service.service import EventService
from app.digital_twin.models import TwinEvent


class StateEngine:
    """Manages the state lifecycle for digital twin entities.

    Supports:
    - Current state queries
    - Historical state (point-in-time)
    - State snapshots and diffs
    - What-if branches for simulation
    - Event-driven replay
    """

    def __init__(self, event_service: EventService) -> None:
        self._event_service = event_service
        self._snapshots: dict[str, list[dict[str, Any]]] = {}
        self._branches: dict[str, dict[str, TwinEntity]] = {}

    def snapshot(self, entity: TwinEntity, label: str = "") -> dict[str, Any]:
        """Take a point-in-time snapshot of an entity's state."""
        snap = {
            "entity_id": entity.id,
            "entity_type": entity.entity_type,
            "state": deepcopy(entity.state),
            "metadata": deepcopy(entity.metadata),
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "label": label,
        }
        self._snapshots.setdefault(entity.id, []).append(snap)
        return snap

    def get_snapshots(self, entity_id: str) -> list[dict[str, Any]]:
        """Return all snapshots for an entity."""
        return list(self._snapshots.get(entity_id, []))

    def diff(self, entity: TwinEntity, snapshot_index: int = -1) -> dict[str, Any]:
        """Compare current entity state against a historical snapshot."""
        snapshots = self._snapshots.get(entity.id, [])
        if not snapshots:
            return {"error": "No snapshots available"}

        old_state = snapshots[snapshot_index]["state"]
        current_state = entity.state

        added = {k: v for k, v in current_state.items() if k not in old_state}
        removed = {k: v for k, v in old_state.items() if k not in current_state}
        changed = {
            k: {"old": old_state[k], "new": current_state[k]}
            for k in current_state
            if k in old_state and current_state[k] != old_state[k]
        }

        return {"added": added, "removed": removed, "changed": changed}

    def create_branch(self, branch_name: str, entities: list[TwinEntity]) -> None:
        """Create a what-if branch with deep copies of entities."""
        self._branches[branch_name] = {
            e.id: TwinEntity(**deepcopy(e.model_dump()))
            for e in entities
        }

    def get_branch(self, branch_name: str) -> dict[str, TwinEntity] | None:
        """Retrieve entities from a what-if branch."""
        return self._branches.get(branch_name)

    def list_branches(self) -> list[str]:
        """List all what-if branch names."""
        return list(self._branches.keys())

    async def replay(self, entity: TwinEntity) -> TwinEntity:
        """Replay all events for an entity to reconstruct state from scratch."""
        events = self._event_service.replay(entity.id)
        replayed = TwinEntity(
            id=entity.id,
            entity_type=entity.entity_type,
            domain=entity.domain,
        )
        for event in events:
            replayed.update_state(event.payload)
            replayed.record_event(event.event_id)
        return replayed
