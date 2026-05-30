from __future__ import annotations


def calculate_reorder_quantity(quantity_on_hand: float, forecast_daily_demand: float, lead_time_days: int, safety_stock: float) -> float:
    target_stock = (forecast_daily_demand * lead_time_days) + safety_stock
    return round(max(target_stock - quantity_on_hand, 0.0), 2)


def inventory_health(quantity_on_hand: float, reorder_point: float, safety_stock: float) -> dict:
    if quantity_on_hand <= safety_stock:
        status = "critical"
    elif quantity_on_hand <= reorder_point:
        status = "reorder"
    else:
        status = "healthy"
    return {"status": status, "coverage_gap": round(max(reorder_point - quantity_on_hand, 0.0), 2)}
