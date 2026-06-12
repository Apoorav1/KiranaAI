"""Default reducers for grocery digital twin events.

Event type names follow the grocery domain config
(`domain_registry/domains/grocery.yaml`): `sale_occurred` and
`inventory_adjusted`.
"""

from __future__ import annotations

from datetime import datetime, timezone

from app.digital_twin.domain import Event, InventoryItem
from app.digital_twin.state_engine.engine import DigitalTwinState, StateEngine


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


def _find_inventory_item(state: DigitalTwinState, product_id: str) -> InventoryItem | None:
    for item in state.inventory.values():
        if item.product_id == product_id:
            return item
    return None


def reduce_sale_occurred(state: DigitalTwinState, event: Event) -> None:
    """Decrements on-hand stock for the sold product, floored at zero."""
    payload = event.payload
    product_id = str(payload.get("product_id", event.entity_id))
    quantity = int(payload.get("quantity", 0))
    if quantity <= 0:
        return
    item = _find_inventory_item(state, product_id)
    if item is None:
        return
    item.on_hand_quantity = max(item.on_hand_quantity - quantity, 0)
    item.updated_at = _utc_now()


def reduce_inventory_adjusted(state: DigitalTwinState, event: Event) -> None:
    """Applies an absolute (`quantity_set`) or relative (`quantity_delta`) stock adjustment."""
    payload = event.payload
    product_id = str(payload.get("product_id", event.entity_id))
    item = _find_inventory_item(state, product_id)
    if item is None:
        return
    if "quantity_set" in payload:
        item.on_hand_quantity = max(int(payload["quantity_set"]), 0)
    elif "quantity_delta" in payload:
        item.on_hand_quantity = max(item.on_hand_quantity + int(payload["quantity_delta"]), 0)
    else:
        return
    item.updated_at = _utc_now()


def register_default_reducers(engine: StateEngine) -> None:
    """Installs the default sales and inventory reducers on a state engine."""
    engine.register_reducer("sale_occurred", reduce_sale_occurred)
    engine.register_reducer("inventory_adjusted", reduce_inventory_adjusted)
