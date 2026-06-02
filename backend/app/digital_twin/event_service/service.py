"""Event Service — manages append-only event log for digital twin state changes."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any
from uuid import uuid4

from app.digital_twin.models import TwinEvent


EventHandler = Callable[[TwinEvent], Any]


class EventService:
    """Manages the event log and dispatches events to registered handlers.

    All state changes in the digital twin are event-driven.
    Events are append-only with idempotency support via event_id.
    """

    def __init__(self) -> None:
        self._events: list[TwinEvent] = []
        self._seen_ids: set[str] = set()
        self._handlers: dict[str, list[EventHandler]] = {}

    async def emit(self, event: TwinEvent) -> bool:
        """Emit an event, dispatching to registered handlers.

        Returns False if the event_id was already processed (idempotent).
        """
        if event.event_id in self._seen_ids:
            return False

        self._seen_ids.add(event.event_id)
        self._events.append(event)

        # Dispatch to handlers
        for handler in self._handlers.get(event.event_type, []):
            await handler(event) if _is_coroutine(handler) else handler(event)

        # Also dispatch to wildcard handlers
        for handler in self._handlers.get("*", []):
            await handler(event) if _is_coroutine(handler) else handler(event)

        return True

    def on(self, event_type: str, handler: EventHandler) -> None:
        """Register a handler for a specific event type. Use '*' for all events."""
        self._handlers.setdefault(event_type, []).append(handler)

    def get_events(
        self,
        entity_id: str | None = None,
        event_type: str | None = None,
        limit: int = 100,
    ) -> list[TwinEvent]:
        """Query the event log with optional filters."""
        results = list(self._events)
        if entity_id:
            results = [e for e in results if e.entity_id == entity_id]
        if event_type:
            results = [e for e in results if e.event_type == event_type]
        return results[-limit:]

    def replay(self, entity_id: str) -> list[TwinEvent]:
        """Return all events for an entity in chronological order for replay."""
        return [e for e in self._events if e.entity_id == entity_id]

    @staticmethod
    def create_event(
        event_type: str,
        entity_id: str,
        entity_type: str,
        domain: str,
        payload: dict[str, Any] | None = None,
        source: str = "",
        correlation_id: str | None = None,
        causation_id: str | None = None,
    ) -> TwinEvent:
        """Helper to create a properly structured TwinEvent."""
        return TwinEvent(
            event_id=str(uuid4()),
            event_type=event_type,
            entity_id=entity_id,
            entity_type=entity_type,
            domain=domain,
            payload=payload or {},
            source=source,
            correlation_id=correlation_id,
            causation_id=causation_id,
        )


def _is_coroutine(func: Any) -> bool:
    import asyncio
    return asyncio.iscoroutinefunction(func)
