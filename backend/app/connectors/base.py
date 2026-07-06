"""Connector abstraction layer for external data sources.

A connector turns an external system (POS/ERP API, CSV export, IoT sensor,
database) into normalized digital-twin :class:`Event` objects. Mock connectors
implement the exact interface a real connector would, so replacing a mock with
a live integration means reimplementing ``test_connection`` and
``fetch_records`` against the real system — nothing downstream changes.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, ClassVar

from pydantic import BaseModel, Field

from app.digital_twin.domain import Event


class ConnectorField(BaseModel):
    """A single configuration field a connector needs from the customer."""

    key: str
    label: str
    required: bool = True
    secret: bool = False
    placeholder: str = ""


class ConnectorSpec(BaseModel):
    """Catalog metadata describing a connector type."""

    type_id: str
    name: str
    category: str  # api | file | sensor | database | manual
    mode: str  # batch | stream
    description: str
    config_fields: list[ConnectorField] = Field(default_factory=list)
    mock: bool = True


class ConnectionTestResult(BaseModel):
    ok: bool
    message: str
    latency_ms: int = 0


class BaseConnector(ABC):
    """Base class for all data-source connectors.

    Subclasses declare a class-level ``spec`` and implement
    ``test_connection`` plus ``fetch_records``. Records are plain dicts with
    ``event_type``, ``entity_type``, ``entity_id``, and ``payload`` keys;
    ``to_events`` converts them into digital-twin events tagged with the
    connector as source.
    """

    spec: ClassVar[ConnectorSpec]

    def __init__(self, instance_id: str, name: str, config: dict[str, Any], store_id: str) -> None:
        self.instance_id = instance_id
        self.name = name
        self.config = config
        self.store_id = store_id
        self._sync_count = 0

    @abstractmethod
    async def test_connection(self) -> ConnectionTestResult:
        """Verifies the connector can reach its source with the given config."""

    @abstractmethod
    async def fetch_records(self) -> list[dict[str, Any]]:
        """Fetches a batch of raw records from the source."""

    def to_events(self, records: list[dict[str, Any]]) -> list[Event]:
        """Converts fetched records into digital-twin events."""
        events = []
        for index, record in enumerate(records):
            events.append(
                Event(
                    store_id=self.store_id,
                    event_type=record.get("event_type", "record.imported"),
                    entity_type=record.get("entity_type", "record"),
                    entity_id=str(record.get("entity_id", f"{self.instance_id}-{self._sync_count}-{index}")),
                    payload=record.get("payload", {}),
                    source=f"connector:{self.spec.type_id}:{self.instance_id}",
                    idempotency_key=f"{self.instance_id}:{self._sync_count}:{index}",
                )
            )
        return events

    def mark_synced(self) -> None:
        """Advances the sync counter used for idempotency keys."""
        self._sync_count += 1


__all__ = [
    "BaseConnector",
    "ConnectionTestResult",
    "ConnectorField",
    "ConnectorSpec",
]
