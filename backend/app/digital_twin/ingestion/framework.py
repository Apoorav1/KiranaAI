"""Ingestion framework skeleton for Sprint 0."""

from __future__ import annotations

from collections.abc import Callable, Iterable

from app.digital_twin.domain import Event
from app.digital_twin.event_service import EventService
from app.digital_twin.ingestion.base import IngestionSink, IngestionSource


class InMemoryIngestionSource:
    """Simple source implementation backed by in-memory records."""

    def __init__(self, name: str, records: Iterable[dict]) -> None:
        self.name = name
        self._records = list(records)

    def fetch(self) -> Iterable[dict]:
        return list(self._records)


class InMemoryIngestionSink:
    """Simple sink implementation used for foundation testing."""

    def __init__(self) -> None:
        self.events: list[Event] = []

    def write(self, event: Event) -> None:
        self.events.append(event)


class IngestionFramework:
    """Coordinates source reads, parsing, sink writes, and event publication."""

    def __init__(self, event_service: EventService, sink: IngestionSink) -> None:
        self._event_service = event_service
        self._sink = sink
        self._sources: dict[str, IngestionSource] = {}

    def register_source(self, source: IngestionSource) -> None:
        """Registers a named ingestion source."""
        self._sources[source.name] = source

    def list_sources(self) -> list[str]:
        """Lists registered ingestion source names."""
        return sorted(self._sources.keys())

    async def ingest(self, source_name: str, parser: Callable[[dict], Event]) -> int:
        """Ingests records from a source and publishes normalized events."""
        source = self._sources.get(source_name)
        if source is None:
            raise ValueError(f"Unknown ingestion source '{source_name}'")

        emitted = 0
        for record in source.fetch():
            event = parser(record)
            self._sink.write(event)
            published = await self._event_service.publish(event)
            if published:
                emitted += 1
        return emitted
