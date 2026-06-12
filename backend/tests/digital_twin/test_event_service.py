from __future__ import annotations

import asyncio

from app.digital_twin.domain import Event
from app.digital_twin.event_service import EventService


def test_publish_is_idempotent_by_idempotency_key() -> None:
    service = EventService()
    event = Event(
        store_id="store-1",
        event_type="inventory.adjusted",
        entity_type="inventory_item",
        entity_id="inv-1",
        idempotency_key="idempotent-1",
    )

    first = asyncio.run(service.publish(event))
    second = asyncio.run(service.publish(event))

    assert first is True
    assert second is False
    assert len(service.get_events()) == 1


def test_subscribers_receive_matching_events() -> None:
    service = EventService()
    received: list[str] = []

    def handler(event: Event) -> None:
        received.append(event.event_type)

    service.subscribe("sale.occurred", handler)
    asyncio.run(
        service.publish(
            Event(
                store_id="store-1",
                event_type="sale.occurred",
                entity_type="sale",
                entity_id="sale-1",
            )
        )
    )

    assert received == ["sale.occurred"]


def test_emit_alias_wildcard_subscriber_and_replay() -> None:
    service = EventService()
    received: list[str] = []

    async def handler(event: Event) -> None:
        received.append(event.entity_id)

    service.on("*", handler)
    first = Event(
        store_id="store-1",
        event_type="inventory.adjusted",
        entity_type="inventory_item",
        entity_id="inv-1",
    )
    second = Event(
        store_id="store-1",
        event_type="inventory.adjusted",
        entity_type="inventory_item",
        entity_id="inv-1",
    )

    assert asyncio.run(service.emit(first)) is True
    assert asyncio.run(service.emit(second)) is True
    assert received == ["inv-1", "inv-1"]
    assert service.replay("inv-1") == [first, second]
    assert service.get_events(limit=1) == [second]
