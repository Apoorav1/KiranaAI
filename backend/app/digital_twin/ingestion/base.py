"""Base interfaces for ingestion pipeline components."""

from __future__ import annotations

from collections.abc import Iterable
from typing import Protocol

from app.digital_twin.domain import Event


class IngestionSource(Protocol):
    """A source capable of yielding raw records for ingestion."""

    name: str

    def fetch(self) -> Iterable[dict]:
        """Fetches raw records from the source."""


class RecordParser(Protocol):
    """Converts raw source records into domain events."""

    def parse(self, raw_record: dict) -> Event:
        """Parses a single record into an event."""


class IngestionSink(Protocol):
    """Persists normalized events before/after event publication."""

    def write(self, event: Event) -> None:
        """Writes an event to sink storage."""
