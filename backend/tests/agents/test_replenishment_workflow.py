from __future__ import annotations

from app.workflows import run_daily_ops, run_promotion, run_replenishment

MILK_SPIKE_CONTEXT = {
    "context_id": "ctx-milk-spike",
    "sales_history": [{"sku": "MILK-500", "quantity": quantity} for quantity in [30, 32, 35, 38, 42, 45, 50]],
    "weather": {"demand_factor": 1.05},
    "quantity_on_hand": 22.0,
    "safety_stock": 15.0,
    "reorder_point": 40.0,
    "lead_time_days": 1,
    "suppliers": [
        {"id": "sup-dairy", "name": "City Dairy Distributors", "rating": 4.6, "lead_time_days": 1},
        {"id": "sup-fmcg", "name": "Mahalaxmi FMCG Wholesale", "rating": 4.1, "lead_time_days": 3},
    ],
    "product": {"id": "prod-milk", "cost": 24.0},
    "price": 28.0,
    "cost": 24.0,
    "cash_available": 10000.0,
    "approval_limit": 5000.0,
}


async def test_milk_demand_spike_demo_scenario(runtime) -> None:
    """Sprint 1 demo: demand spike on milk triggers forecast refresh and replenishment recommendation."""
    result = await run_replenishment(runtime.registry, dict(MILK_SPIKE_CONTEXT))

    # Forecast refreshed above the recent average because of the spike trend.
    assert result["forecast_units"] > 35.0

    # Low stock against the forecast produces a reorder recommendation.
    assert result["reorder_quantity"] > 0.0

    # Procurement drafts a purchase order from the best-rated supplier.
    purchase_order = result["purchase_order"]
    assert purchase_order["supplier_id"] == "sup-dairy"
    assert purchase_order["total_cost"] == round(result["reorder_quantity"] * 24.0, 2)

    # Finance approves: spend fits cash and margin clears the minimum.
    assert result["approval"]["approved"] is True

    # Every stage carries its full agent execution result for traceability.
    for key in ("forecast", "inventory_review", "procurement_review", "financial"):
        assert result[key]["decision"]["agent_name"]


async def test_replenishment_rejects_when_margin_is_too_thin(runtime) -> None:
    context = dict(MILK_SPIKE_CONTEXT)
    context.update({"price": 24.5, "cost": 24.0, "minimum_margin": 0.12})
    result = await run_replenishment(runtime.registry, context)
    assert result["approval"]["approved"] is False


async def test_daily_ops_workflow_produces_briefing_and_recommendations(runtime) -> None:
    result = await run_daily_ops(runtime.registry, {"quantity_on_hand": 30.0, "reorder_point": 10.0})
    assert result["morning_briefing"]["decision"]["agent_name"] == "store_manager"
    assert result["recommendations"]["decision"]["agent_name"] == "inventory"
    assert result["customer_actions"]["decision"]["agent_name"] == "customer"


async def test_promotion_workflow_runs_three_agents(runtime) -> None:
    result = await run_promotion(runtime.registry, {"category": "dairy", "price": 28.0, "cost": 24.0})
    assert result["merchandising"]["decision"]["agent_name"] == "merchandising"
    assert result["marketing"]["decision"]["agent_name"] == "marketing"
    assert result["financial"]["decision"]["agent_name"] == "financial"
