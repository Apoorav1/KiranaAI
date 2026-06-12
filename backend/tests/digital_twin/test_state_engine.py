from __future__ import annotations

from datetime import datetime, timedelta, timezone
from decimal import Decimal

from app.digital_twin.domain import Customer, Event, InventoryItem, Product, Promotion, Sale, Store, Vendor
from app.digital_twin.state_engine import StateEngine


def test_state_engine_upserts_domain_entities() -> None:
    engine = StateEngine()

    engine.set_store(
        Store(
            store_id="store-1",
            name="Kirana One",
            city="Seattle",
            state="WA",
        )
    )
    engine.upsert_product(
        Product(
            product_id="product-1",
            store_id="store-1",
            sku="SKU-1",
            name="Milk",
            department="Dairy",
            category="Milk",
            base_price=Decimal("2.99"),
            cost=Decimal("2.10"),
            vendor_id="vendor-1",
        )
    )

    state = engine.get_state()
    assert state.store is not None
    assert state.store.store_id == "store-1"
    assert "product-1" in state.products


def test_state_engine_applies_registered_reducer() -> None:
    engine = StateEngine()
    inventory_item = InventoryItem(
        inventory_item_id="inv-1",
        store_id="store-1",
        product_id="product-1",
        on_hand_quantity=10,
    )
    engine.upsert_inventory_item(inventory_item)

    def reduce_sale(state, event: Event) -> None:
        item = state.inventory["inv-1"]
        qty = int(event.payload.get("quantity", 0))
        state.inventory["inv-1"] = item.model_copy(update={"on_hand_quantity": item.on_hand_quantity - qty})

    engine.register_reducer("sale.occurred", reduce_sale)

    engine.apply_event(
        Event(
            store_id="store-1",
            event_type="sale.occurred",
            entity_type="sale",
            entity_id="sale-1",
            payload={"quantity": 3},
        )
    )

    state = engine.get_state()
    assert state.inventory["inv-1"].on_hand_quantity == 7


def test_state_engine_snapshots_current_state() -> None:
    engine = StateEngine()
    first = engine.snapshot()
    second = engine.snapshot()

    assert first is not second
    assert len(engine.snapshots()) == 2


def test_state_engine_records_remaining_domain_entities_and_unhandled_events() -> None:
    engine = StateEngine()
    now = datetime.now(timezone.utc)

    engine.upsert_vendor(
        Vendor(
            vendor_id="vendor-1",
            name="Vendor One",
            city="Seattle",
            state="WA",
        )
    )
    engine.upsert_customer(
        Customer(
            customer_id="customer-1",
            store_id="store-1",
            loyalty_member=True,
        )
    )
    engine.upsert_promotion(
        Promotion(
            promotion_id="promo-1",
            store_id="store-1",
            name="Milk Week",
            product_ids=["product-1"],
            start_at=now,
            end_at=now + timedelta(days=7),
            discount_pct=10,
        )
    )
    engine.record_sale(
        Sale(
            sale_id="sale-1",
            store_id="store-1",
            basket_id="basket-1",
            total_amount=Decimal("12.50"),
        )
    )
    state = engine.apply_event(
        Event(
            store_id="store-1",
            event_type="unhandled.event",
            entity_type="store",
            entity_id="store-1",
        )
    )

    assert "vendor-1" in state.vendors
    assert "customer-1" in state.customers
    assert "promo-1" in state.promotions
    assert "sale-1" in state.sales
    assert len(state.event_ids) == 1
