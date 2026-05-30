from __future__ import annotations


def gross_margin(price: float, cost: float) -> float:
    return round(((price - cost) / price), 4) if price else 0.0


def inventory_turnover(cost_of_goods_sold: float, average_inventory: float) -> float:
    return round(cost_of_goods_sold / average_inventory, 2) if average_inventory else 0.0


def summarize_kpis(metrics: dict[str, float]) -> str:
    return ", ".join(f"{key}={value:.2f}" for key, value in metrics.items())
