from __future__ import annotations

from collections import defaultdict


def aggregate_sales(sales_history: list[dict]) -> dict[str, float]:
    totals: dict[str, float] = defaultdict(float)
    for row in sales_history:
        totals[row.get("sku", "unknown")] += float(row.get("quantity", 0.0))
    return dict(totals)


def moving_average_forecast(sales_history: list[dict], periods: int = 7) -> float:
    if not sales_history:
        return 0.0
    quantities = [float(row.get("quantity", 0.0)) for row in sales_history][-periods:]
    return round(sum(quantities) / max(len(quantities), 1), 2)
