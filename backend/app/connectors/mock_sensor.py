"""Mock IoT sensor stream connector.

Simulates in-store sensors (cold-storage temperature, door footfall, smart
shelf weight). A real implementation would subscribe to an MQTT topic or a
gateway webhook; the record shape and event types stay identical.
"""

from __future__ import annotations

import random
from typing import Any

from app.connectors.base import BaseConnector, ConnectionTestResult, ConnectorField, ConnectorSpec

_SENSOR_PROFILES = {
    "temperature": {"unit": "°C", "base": 4.0, "jitter": 1.2, "entity": "cold-storage-1"},
    "footfall": {"unit": "visitors/interval", "base": 14.0, "jitter": 9.0, "entity": "entrance-counter"},
    "shelf_weight": {"unit": "kg", "base": 32.0, "jitter": 5.0, "entity": "smart-shelf-a3"},
}


class SensorStreamConnector(BaseConnector):
    """Emits simulated sensor readings as digital-twin events."""

    spec = ConnectorSpec(
        type_id="sensor-stream",
        name="Sensor / IoT feed",
        category="sensor",
        mode="stream",
        description="Stream readings from in-store sensors: cold-storage temperature, footfall counters, or smart shelves (MQTT/webhook in production).",
        config_fields=[
            ConnectorField(key="sensor_type", label="Sensor type", placeholder="temperature | footfall | shelf_weight"),
            ConnectorField(key="device_id", label="Device ID", required=False, placeholder="cold-storage-1"),
        ],
    )

    async def test_connection(self) -> ConnectionTestResult:
        sensor_type = self.config.get("sensor_type", "temperature")
        if sensor_type not in _SENSOR_PROFILES:
            supported = ", ".join(sorted(_SENSOR_PROFILES))
            return ConnectionTestResult(ok=False, message=f"Unknown sensor type '{sensor_type}'. Supported: {supported}")
        return ConnectionTestResult(ok=True, message=f"Device online, {sensor_type} telemetry available", latency_ms=36)

    async def fetch_records(self) -> list[dict[str, Any]]:
        return self.generate_readings(count=10)

    def generate_readings(self, count: int) -> list[dict[str, Any]]:
        sensor_type = self.config.get("sensor_type", "temperature")
        profile = _SENSOR_PROFILES.get(sensor_type, _SENSOR_PROFILES["temperature"])
        device_id = self.config.get("device_id") or profile["entity"]
        rng = random.Random(f"{self.instance_id}:{self._sync_count}")
        records = []
        for index in range(count):
            value = round(profile["base"] + rng.uniform(-profile["jitter"], profile["jitter"]), 2)
            records.append(
                {
                    "event_type": f"sensor.{sensor_type}.reading",
                    "entity_type": "sensor",
                    "entity_id": device_id,
                    "payload": {
                        "sensor_type": sensor_type,
                        "device_id": device_id,
                        "value": max(value, 0.0),
                        "unit": profile["unit"],
                        "sequence": self._sync_count * count + index,
                    },
                }
            )
        return records
