"""Connector service: catalog, instance lifecycle, and sync orchestration."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field

from app.connectors.base import BaseConnector, ConnectionTestResult, ConnectorSpec
from app.connectors.csv_upload import CsvUploadConnector
from app.connectors.mock_database import MockDatabaseConnector
from app.connectors.mock_rest import MockRestApiConnector
from app.connectors.mock_sensor import SensorStreamConnector
from app.digital_twin.event_service import EventService

CONNECTOR_TYPES: dict[str, type[BaseConnector]] = {
    connector.spec.type_id: connector
    for connector in (MockRestApiConnector, CsvUploadConnector, SensorStreamConnector, MockDatabaseConnector)
}


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


class ConnectorInstanceInfo(BaseModel):
    """API-facing view of a configured connector instance."""

    id: str
    type_id: str
    name: str
    status: str = "connected"  # connected | error | pending
    status_message: str = ""
    config: dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=_utc_now)
    last_sync_at: datetime | None = None
    total_records: int = 0


class SyncResult(BaseModel):
    connector_id: str
    records_fetched: int
    events_published: int
    synced_at: datetime = Field(default_factory=_utc_now)


class ConnectorService:
    """Manages connector instances and routes their records into the event stream."""

    def __init__(self, event_service: EventService, store_id: str) -> None:
        self._event_service = event_service
        self._store_id = store_id
        self._connectors: dict[str, BaseConnector] = {}
        self._info: dict[str, ConnectorInstanceInfo] = {}

    def catalog(self) -> list[ConnectorSpec]:
        return [connector.spec for connector in CONNECTOR_TYPES.values()]

    def list_instances(self) -> list[ConnectorInstanceInfo]:
        return [self._redacted(info) for info in self._info.values()]

    def get_connector(self, connector_id: str) -> BaseConnector:
        connector = self._connectors.get(connector_id)
        if connector is None:
            raise KeyError(connector_id)
        return connector

    async def create_instance(self, type_id: str, name: str, config: dict[str, Any]) -> ConnectorInstanceInfo:
        connector_cls = CONNECTOR_TYPES.get(type_id)
        if connector_cls is None:
            raise ValueError(f"Unknown connector type '{type_id}'")
        instance_id = str(uuid4())[:8]
        connector = connector_cls(instance_id, name, config, self._store_id)
        test = await connector.test_connection()
        info = ConnectorInstanceInfo(
            id=instance_id,
            type_id=type_id,
            name=name,
            config=config,
            status="connected" if test.ok else "error",
            status_message=test.message,
        )
        self._connectors[instance_id] = connector
        self._info[instance_id] = info
        return self._redacted(info)

    def delete_instance(self, connector_id: str) -> None:
        self._connectors.pop(connector_id, None)
        if self._info.pop(connector_id, None) is None:
            raise KeyError(connector_id)

    async def test(self, connector_id: str) -> ConnectionTestResult:
        connector = self.get_connector(connector_id)
        result = await connector.test_connection()
        info = self._info[connector_id]
        info.status = "connected" if result.ok else "error"
        info.status_message = result.message
        return result

    async def sync(self, connector_id: str) -> SyncResult:
        connector = self.get_connector(connector_id)
        records = await connector.fetch_records()
        events = connector.to_events(records)
        published = 0
        for event in events:
            if await self._event_service.publish(event):
                published += 1
        connector.mark_synced()
        info = self._info[connector_id]
        info.last_sync_at = _utc_now()
        info.total_records += published
        return SyncResult(connector_id=connector_id, records_fetched=len(records), events_published=published)

    def activity(self, limit: int = 50) -> list[dict[str, Any]]:
        """Recent events that originated from any connector."""
        events = [event for event in self._event_service.get_events(limit=500) if event.source.startswith("connector:")]
        return [event.model_dump(mode="json") for event in events[-limit:]]

    def _redacted(self, info: ConnectorInstanceInfo) -> ConnectorInstanceInfo:
        """Returns a copy with secret config values masked."""
        connector_cls = CONNECTOR_TYPES[info.type_id]
        secret_keys = {field.key for field in connector_cls.spec.config_fields if field.secret}
        redacted = info.model_copy(deep=True)
        redacted.config = {
            key: ("••••••" if key in secret_keys and value else value) for key, value in info.config.items()
        }
        return redacted


async def seed_demo_connectors(service: ConnectorService) -> None:
    """Pre-connects demo sources so a fresh install has live-looking data."""
    pos = await service.create_instance(
        "rest-api",
        "FreshPOS Cloud (demo)",
        {"base_url": "https://demo.freshpos.example.com/api/v1", "api_key": "demo-key-000", "resource": "sales"},
    )
    sensor = await service.create_instance(
        "sensor-stream",
        "Cold storage sensor (demo)",
        {"sensor_type": "temperature", "device_id": "cold-storage-1"},
    )
    await service.sync(pos.id)
    await service.sync(sensor.id)


__all__ = [
    "CONNECTOR_TYPES",
    "ConnectorInstanceInfo",
    "ConnectorService",
    "SyncResult",
    "seed_demo_connectors",
]
