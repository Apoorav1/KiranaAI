from __future__ import annotations


def select_supplier(suppliers: list[dict]) -> dict | None:
    if not suppliers:
        return None
    return sorted(suppliers, key=lambda supplier: (-float(supplier.get("rating", 0.0)), float(supplier.get("lead_time_days", 999))))[0]


def build_purchase_order_payload(product: dict, supplier: dict, quantity: float, requested_by_agent: str) -> dict:
    unit_cost = float(product.get("cost", 0.0))
    return {
        "product_id": product.get("id"),
        "supplier_id": supplier.get("id"),
        "quantity": quantity,
        "unit_cost": unit_cost,
        "total_cost": round(quantity * unit_cost, 2),
        "requested_by_agent": requested_by_agent,
    }
