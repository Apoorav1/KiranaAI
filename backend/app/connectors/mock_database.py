"""Mock database connector simulating an enterprise inventory database."""

from __future__ import annotations

from typing import Any

from app.connectors.base import BaseConnector, ConnectionTestResult, ConnectorField, ConnectorSpec

_INVENTORY_ROWS = [
    {"sku": "MILK-500", "product_name": "Amul Milk 500ml", "on_hand": 42, "reorder_point": 40},
    {"sku": "BREAD-WHT", "product_name": "Britannia White Bread", "on_hand": 18, "reorder_point": 25},
    {"sku": "RICE-5KG", "product_name": "India Gate Basmati 5kg", "on_hand": 12, "reorder_point": 8},
    {"sku": "ATTA-10KG", "product_name": "Aashirvaad Atta 10kg", "on_hand": 9, "reorder_point": 10},
    {"sku": "OIL-1L", "product_name": "Fortune Sunflower Oil 1L", "on_hand": 30, "reorder_point": 20},
    {"sku": "SUGAR-1KG", "product_name": "Madhur Sugar 1kg", "on_hand": 55, "reorder_point": 30},
    {"sku": "TEA-250G", "product_name": "Tata Tea Gold 250g", "on_hand": 21, "reorder_point": 15},
    {"sku": "EGGS-12", "product_name": "Farm Eggs (dozen)", "on_hand": 7, "reorder_point": 12},
]

_SUPPORTED_ENGINES = {"postgresql", "mysql", "sqlserver", "oracle"}


class MockDatabaseConnector(BaseConnector):
    """Simulates a read-only sync from an enterprise SQL database.

    A real implementation would run ``SELECT`` queries against the configured
    table (or use CDC); this mock returns a canned inventory snapshot.
    """

    spec = ConnectorSpec(
        type_id="sql-database",
        name="SQL database (ERP / WMS)",
        category="database",
        mode="batch",
        description="Read-only sync from an existing ERP, WMS, or distributor database table (PostgreSQL, MySQL, SQL Server, Oracle).",
        config_fields=[
            ConnectorField(key="engine", label="Engine", placeholder="postgresql"),
            ConnectorField(key="host", label="Host", placeholder="db.internal.example.com"),
            ConnectorField(key="database", label="Database", placeholder="erp_prod"),
            ConnectorField(key="table", label="Table / view", placeholder="inventory_positions"),
            ConnectorField(key="password", label="Password", secret=True),
        ],
    )

    async def test_connection(self) -> ConnectionTestResult:
        engine = str(self.config.get("engine", "")).lower()
        if engine not in _SUPPORTED_ENGINES:
            supported = ", ".join(sorted(_SUPPORTED_ENGINES))
            return ConnectionTestResult(ok=False, message=f"Unsupported engine '{engine}'. Supported: {supported}")
        if not self.config.get("host") or not self.config.get("database"):
            return ConnectionTestResult(ok=False, message="Host and database are required")
        return ConnectionTestResult(ok=True, message=f"Connected to {engine} (simulated), schema readable", latency_ms=212)

    async def fetch_records(self) -> list[dict[str, Any]]:
        table = self.config.get("table", "inventory_positions")
        return [
            {
                "event_type": "inventory.synced",
                "entity_type": "inventory_item",
                "entity_id": row["sku"],
                "payload": {**row, "source_table": table},
            }
            for row in _INVENTORY_ROWS
        ]
