from __future__ import annotations

from datetime import datetime, timedelta, timezone
from decimal import Decimal

import pytest

from app.digital_twin.domain import Basket, BasketItem, Event, InventoryItem, Product, Promotion, Sale, Vendor


def test_basket_subtotal_is_computed_from_lines() -> None:
    basket = Basket(
        basket_id="basket-1",
        store_id="store-1",
        customer_id="customer-1",
        items=[
            BasketItem(product_id="p1", quantity=2, unit_price=Decimal("10.50")),
            BasketItem(
                product_id="p2",
                quantity=1,
                unit_price=Decimal("8.00"),
                discount_amount=Decimal("1.00"),
            ),
        ],
    )

    assert basket.subtotal == Decimal("28.00")


def test_product_rejects_negative_money_values() -> None:
    with pytest.raises(ValueError, match="monetary values must be non-negative"):
        Product(
            product_id="p1",
            store_id="store-1",
            sku="SKU-1",
            name="Milk",
            department="Dairy",
            category="Milk",
            base_price=Decimal("-1.00"),
            cost=Decimal("0.50"),
            vendor_id="vendor-1",
        )


def test_inventory_item_rejects_negative_quantities() -> None:
    with pytest.raises(ValueError, match="quantity values must be non-negative"):
        InventoryItem(
            inventory_item_id="inv-1",
            store_id="store-1",
            product_id="product-1",
            on_hand_quantity=-1,
        )


def test_vendor_rejects_negative_lead_time() -> None:
    with pytest.raises(ValueError, match="lead_time_days must be non-negative"):
        Vendor(
            vendor_id="vendor-1",
            name="Vendor One",
            city="Seattle",
            state="WA",
            lead_time_days=-2,
        )


def test_basket_item_requires_positive_quantity() -> None:
    with pytest.raises(ValueError, match="quantity must be greater than zero"):
        BasketItem(product_id="product-1", quantity=0, unit_price=Decimal("1.00"))


def test_sale_rejects_negative_total_amount() -> None:
    with pytest.raises(ValueError, match="total_amount must be non-negative"):
        Sale(
            sale_id="sale-1",
            store_id="store-1",
            basket_id="basket-1",
            total_amount=Decimal("-0.01"),
        )


def test_event_idempotency_key_defaults_to_event_id() -> None:
    event = Event(
        store_id="store-1",
        event_type="sale.occurred",
        entity_type="sale",
        entity_id="sale-1",
    )
    assert event.resolved_idempotency_key() == event.event_id


def test_event_uses_explicit_idempotency_key() -> None:
    event = Event(
        store_id="store-1",
        event_type="sale.occurred",
        entity_type="sale",
        entity_id="sale-1",
        idempotency_key="external-sale-1",
    )
    assert event.resolved_idempotency_key() == "external-sale-1"


def test_promotion_discount_validation_range() -> None:
    now = datetime.now(timezone.utc)
    with pytest.raises(ValueError, match="discount_pct must be between 0 and 100"):
        Promotion(
            promotion_id="promo-1",
            store_id="store-1",
            name="Too High",
            start_at=now,
            end_at=now + timedelta(days=1),
            discount_pct=130,
        )
