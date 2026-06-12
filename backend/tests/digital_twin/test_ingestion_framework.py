from __future__ import annotations

import asyncio
import pytest

from app.digital_twin.domain import Event
from app.digital_twin.event_service import EventService
from app.digital_twin.ingestion import InMemoryIngestionSink, InMemoryIngestionSource, IngestionFramework


def test_ingestion_framework_ingests_and_publishes_events() -> None:
    event_service = EventService()
    sink = InMemoryIngestionSink()
    framework = IngestionFramework(event_service=event_service, sink=sink)

    framework.register_source(
        InMemoryIngestionSource(
            name="sales_feed",
            records=[
                {
                    "store_id": "store-1",
                    "event_type": "sale.occurred",
                    "entity_type": "sale",
                    "entity_id": "sale-1",
                }
            ],
        )
    )

    def parser(record: dict) -> Event:
        return Event(**record)

    emitted = asyncio.run(framework.ingest("sales_feed", parser))

    assert emitted == 1
    assert len(sink.events) == 1
    assert len(event_service.get_events()) == 1


def test_ingestion_framework_rejects_unknown_source() -> None:
    framework = IngestionFramework(event_service=EventService(), sink=InMemoryIngestionSink())

    with pytest.raises(ValueError, match="Unknown ingestion source"):
        asyncio.run(framework.ingest("unknown", lambda record: Event(**record)))
