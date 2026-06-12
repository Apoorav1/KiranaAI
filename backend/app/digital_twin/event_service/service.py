"""Event framework for append-only digital twin state changes."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from app.digital_twin.domain import Event


EventHandler = Callable[[Event], Any]


class EventService:
    """Manages append-only event log and dispatches events to subscribers."""

    def __init__(self) -> None:
        self._events: list[Event] = []
        self._seen_keys: set[str] = set()
        self._handlers: dict[str, list[EventHandler]] = {}

    async def publish(self, event: Event) -> bool:
        """Publishes an event and notifies subscribers.

        Returns False when the event's idempotency key has already been seen.
        """
        idempotency_key = event.resolved_idempotency_key()
        if idempotency_key in self._seen_keys:
            return False

        self._seen_keys.add(idempotency_key)
        self._events.append(event)

        # Dispatch event-type handlers.
        for handler in self._handlers.get(event.event_type, []):
            await handler(event) if _is_coroutine(handler) else handler(event)

        # Dispatch wildcard handlers.
        for handler in self._handlers.get("*", []):
            await handler(event) if _is_coroutine(handler) else handler(event)

        return True

    async def emit(self, event: Event) -> bool:
        """Backward-compatible alias for publish."""
        return await self.publish(event)

    def subscribe(self, event_type: str, handler: EventHandler) -> None:
        """Registers a handler for an event type. Use '*' as a wildcard."""
        self._handlers.setdefault(event_type, []).append(handler)

    def on(self, event_type: str, handler: EventHandler) -> None:
        """Backward-compatible alias for subscribe."""
        self.subscribe(event_type, handler)

    def get_events(
        self,
        entity_id: str | None = None,
        event_type: str | None = None,
        limit: int = 100,
    ) -> list[Event]:
        """Query the event log with optional filters."""
        results = list(self._events)
        if entity_id:
            results = [e for e in results if e.entity_id == entity_id]
        if event_type:
            results = [e for e in results if e.event_type == event_type]
        return results[-limit:]

    def replay(self, entity_id: str) -> list[Event]:
        """Return all events for an entity in chronological order for replay."""
        return [e for e in self._events if e.entity_id == entity_id]


def _is_coroutine(func: Any) -> bool:
    import asyncio
    return asyncio.iscoroutinefunction(func)
