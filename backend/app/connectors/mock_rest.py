"""Mock REST API connector simulating a cloud POS / commerce API."""

from __future__ import annotations

import random
from typing import Any

from app.connectors.base import BaseConnector, ConnectionTestResult, ConnectorField, ConnectorSpec

_SAMPLE_SKUS = [
    ("MILK-500", "Amul Milk 500ml", 28.0),
    ("BREAD-WHT", "Britannia White Bread", 45.0),
    ("RICE-5KG", "India Gate Basmati 5kg", 520.0),
    ("ATTA-10KG", "Aashirvaad Atta 10kg", 425.0),
    ("OIL-1L", "Fortune Sunflower Oil 1L", 145.0),
    ("SUGAR-1KG", "Madhur Sugar 1kg", 44.0),
    ("TEA-250G", "Tata Tea Gold 250g", 140.0),
    ("EGGS-12", "Farm Eggs (dozen)", 84.0),
]


class MockRestApiConnector(BaseConnector):
    """Simulates pulling sales transactions from a REST commerce API.

    A real implementation would page through ``{base_url}/{resource}`` with the
    supplied credentials; this mock generates a deterministic batch of
    believable POS transactions per sync instead.
    """

    spec = ConnectorSpec(
        type_id="rest-api",
        name="REST API (POS / Commerce)",
        category="api",
        mode="batch",
        description="Pull orders and sales from any REST endpoint such as a cloud POS, ONDC seller app, or e-commerce backend.",
        config_fields=[
            ConnectorField(key="base_url", label="Base URL", placeholder="https://pos.example.com/api/v1"),
            ConnectorField(key="api_key", label="API key", secret=True, placeholder="sk-..."),
            ConnectorField(key="resource", label="Resource", required=False, placeholder="sales"),
        ],
    )

    async def test_connection(self) -> ConnectionTestResult:
        base_url = str(self.config.get("base_url", "")).strip()
        if not base_url.startswith(("http://", "https://")):
            return ConnectionTestResult(ok=False, message="Base URL must start with http:// or https://")
        if not self.config.get("api_key"):
            return ConnectionTestResult(ok=False, message="API key is required")
        return ConnectionTestResult(ok=True, message=f"Reached {base_url} (simulated 200 OK)", latency_ms=118)

    async def fetch_records(self) -> list[dict[str, Any]]:
        rng = random.Random(f"{self.instance_id}:{self._sync_count}")
        records = []
        for index in range(rng.randint(8, 14)):
            sku, product_name, price = rng.choice(_SAMPLE_SKUS)
            quantity = rng.randint(1, 6)
            records.append(
                {
                    "event_type": "sale.recorded",
                    "entity_type": "sale",
                    "entity_id": f"{self.instance_id}-sale-{self._sync_count}-{index}",
                    "payload": {
                        "sku": sku,
                        "product_name": product_name,
                        "quantity": quantity,
                        "unit_price": price,
                        "total": round(price * quantity, 2),
                        "channel": "pos",
                    },
                }
            )
        return records
