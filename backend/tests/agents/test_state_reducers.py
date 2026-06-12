from __future__ import annotations

from app.digital_twin.domain import Event, InventoryItem
from app.digital_twin.state_engine import StateEngine, register_default_reducers


def _engine_with_stock(on_hand: int = 50) -> StateEngine:
    engine = StateEngine()
    register_default_reducers(engine)
    engine.upsert_inventory_item(
        InventoryItem(
            inventory_item_id="inv-milk",
            store_id="store-1",
            product_id="prod-milk",
            on_hand_quantity=on_hand,
            reorder_point=40,
            reorder_quantity=60,
        )
    )
    return engine


def _event(event_type: str, payload: dict) -> Event:
    return Event(
        store_id="store-1",
        event_type=event_type,
        entity_type="product",
        entity_id="prod-milk",
        payload=payload,
    )


def test_sale_occurred_decrements_on_hand_stock() -> None:
    engine = _engine_with_stock(50)
    state = engine.apply_event(_event("sale_occurred", {"product_id": "prod-milk", "quantity": 8}))
    assert state.inventory["inv-milk"].on_hand_quantity == 42


def test_sale_occurred_floors_stock_at_zero() -> None:
    engine = _engine_with_stock(5)
    state = engine.apply_event(_event("sale_occurred", {"quantity": 12}))
    assert state.inventory["inv-milk"].on_hand_quantity == 0


def test_sale_occurred_ignores_unknown_product_and_zero_quantity() -> None:
    engine = _engine_with_stock(50)
    engine.apply_event(_event("sale_occurred", {"product_id": "prod-unknown", "quantity": 3}))
    state = engine.apply_event(_event("sale_occurred", {"product_id": "prod-milk", "quantity": 0}))
    assert state.inventory["inv-milk"].on_hand_quantity == 50


def test_inventory_adjusted_applies_delta_and_absolute_set() -> None:
    engine = _engine_with_stock(50)
    engine.apply_event(_event("inventory_adjusted", {"quantity_delta": -10}))
    state = engine.apply_event(_event("inventory_adjusted", {"quantity_set": 75}))
    assert state.inventory["inv-milk"].on_hand_quantity == 75

    state = engine.apply_event(_event("inventory_adjusted", {"quantity_delta": -100}))
    assert state.inventory["inv-milk"].on_hand_quantity == 0


def test_inventory_adjusted_without_quantity_fields_is_a_no_op() -> None:
    engine = _engine_with_stock(50)
    state = engine.apply_event(_event("inventory_adjusted", {"note": "cycle count pending"}))
    assert state.inventory["inv-milk"].on_hand_quantity == 50
