from __future__ import annotations

from app.tools import (
    aggregate_sales,
    build_purchase_order_payload,
    fetch_weather_signal,
    gross_margin,
    inventory_turnover,
    select_supplier,
    summarize_kpis,
)


def test_aggregate_sales_totals_by_sku() -> None:
    totals = aggregate_sales(
        [
            {"sku": "MILK-500", "quantity": 4},
            {"sku": "MILK-500", "quantity": 6},
            {"sku": "BREAD-400", "quantity": 2},
            {"quantity": 1},
        ]
    )
    assert totals == {"MILK-500": 10.0, "BREAD-400": 2.0, "unknown": 1.0}


def test_analytics_helpers() -> None:
    assert gross_margin(28.0, 24.0) == 0.1429
    assert gross_margin(0.0, 24.0) == 0.0
    assert inventory_turnover(1000.0, 250.0) == 4.0
    assert inventory_turnover(1000.0, 0.0) == 0.0
    assert summarize_kpis({"margin": 0.143, "turns": 4.0}) == "margin=0.14, turns=4.00"


def test_select_supplier_prefers_rating_then_lead_time() -> None:
    suppliers = [
        {"id": "a", "rating": 4.1, "lead_time_days": 1},
        {"id": "b", "rating": 4.6, "lead_time_days": 3},
        {"id": "c", "rating": 4.6, "lead_time_days": 2},
    ]
    assert select_supplier(suppliers)["id"] == "c"
    assert select_supplier([]) is None


def test_build_purchase_order_payload_computes_total() -> None:
    payload = build_purchase_order_payload({"id": "prod-1", "cost": 24.0}, {"id": "sup-1"}, 33.8, "procurement")
    assert payload["total_cost"] == 811.2
    assert payload["requested_by_agent"] == "procurement"


async def test_fetch_weather_signal_defaults_without_coordinates() -> None:
    signal = await fetch_weather_signal("https://example.invalid/forecast")
    assert signal == {"temperature": 30, "precipitation_probability": 0, "demand_factor": 1.0}


async def test_fetch_weather_signal_maps_precipitation_to_demand_factor(monkeypatch) -> None:
    class StubResponse:
        def raise_for_status(self) -> None:
            pass

        def json(self) -> dict:
            return {"current": {"temperature_2m": 24, "precipitation_probability": 80}}

    class StubClient:
        def __init__(self, timeout: float):
            pass

        async def __aenter__(self) -> "StubClient":
            return self

        async def __aexit__(self, *exc) -> bool:
            return False

        async def get(self, url: str, params: dict | None = None) -> StubResponse:
            return StubResponse()

    monkeypatch.setattr("app.tools.weather.httpx.AsyncClient", StubClient)
    signal = await fetch_weather_signal("https://example.invalid/forecast", latitude=19.07, longitude=72.87)
    assert signal == {"temperature": 24, "precipitation_probability": 80.0, "demand_factor": 0.9}
