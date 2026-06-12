"""Pydantic domain models for Grocery Digital Twin Sprint 0."""

from __future__ import annotations

from datetime import datetime, timezone
from decimal import Decimal
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field, field_validator


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Store(BaseModel):
    """Represents a physical grocery store."""

    store_id: str
    tenant_id: str = "default-tenant"
    name: str
    city: str
    state: str
    timezone: str = "UTC"
    created_at: datetime = Field(default_factory=_utc_now)


class Product(BaseModel):
    """Represents a sellable SKU in the grocery catalog."""

    product_id: str
    tenant_id: str = "default-tenant"
    store_id: str
    sku: str
    name: str
    department: str
    category: str
    base_price: Decimal
    cost: Decimal
    vendor_id: str
    perishable: bool = False

    @field_validator("base_price", "cost")
    @classmethod
    def validate_money(cls, value: Decimal) -> Decimal:
        if value < 0:
            raise ValueError("monetary values must be non-negative")
        return value


class InventoryItem(BaseModel):
    """Represents current stock position for a product at a store."""

    inventory_item_id: str
    tenant_id: str = "default-tenant"
    store_id: str
    product_id: str
    on_hand_quantity: int = 0
    reorder_point: int = 0
    reorder_quantity: int = 0
    updated_at: datetime = Field(default_factory=_utc_now)

    @field_validator("on_hand_quantity", "reorder_point", "reorder_quantity")
    @classmethod
    def validate_quantity(cls, value: int) -> int:
        if value < 0:
            raise ValueError("quantity values must be non-negative")
        return value


class Vendor(BaseModel):
    """Represents a supplier for grocery products."""

    vendor_id: str
    tenant_id: str = "default-tenant"
    name: str
    city: str
    state: str
    lead_time_days: int = 1
    minimum_order_value: Decimal = Decimal("0")
    active: bool = True

    @field_validator("lead_time_days")
    @classmethod
    def validate_lead_time(cls, value: int) -> int:
        if value < 0:
            raise ValueError("lead_time_days must be non-negative")
        return value


class Customer(BaseModel):
    """Represents a customer profile."""

    customer_id: str
    tenant_id: str = "default-tenant"
    store_id: str
    segment: str = "general"
    loyalty_member: bool = False
    joined_at: datetime = Field(default_factory=_utc_now)


class BasketItem(BaseModel):
    """Represents a line item in a basket."""

    product_id: str
    quantity: int
    unit_price: Decimal
    discount_amount: Decimal = Decimal("0")

    @field_validator("quantity")
    @classmethod
    def validate_quantity(cls, value: int) -> int:
        if value <= 0:
            raise ValueError("quantity must be greater than zero")
        return value

    @property
    def line_total(self) -> Decimal:
        gross = self.unit_price * self.quantity
        return gross - self.discount_amount


class Basket(BaseModel):
    """Represents a shopping basket."""

    basket_id: str
    tenant_id: str = "default-tenant"
    store_id: str
    customer_id: str
    items: list[BasketItem] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=_utc_now)

    @property
    def subtotal(self) -> Decimal:
        return sum((item.line_total for item in self.items), start=Decimal("0"))


class Sale(BaseModel):
    """Represents a finalized checkout transaction."""

    sale_id: str
    tenant_id: str = "default-tenant"
    store_id: str
    basket_id: str
    sold_at: datetime = Field(default_factory=_utc_now)
    total_amount: Decimal
    promotion_ids: list[str] = Field(default_factory=list)

    @field_validator("total_amount")
    @classmethod
    def validate_total_amount(cls, value: Decimal) -> Decimal:
        if value < 0:
            raise ValueError("total_amount must be non-negative")
        return value


class Promotion(BaseModel):
    """Represents a product promotion window."""

    promotion_id: str
    tenant_id: str = "default-tenant"
    store_id: str
    name: str
    product_ids: list[str] = Field(default_factory=list)
    start_at: datetime
    end_at: datetime
    discount_pct: float = 0.0

    @field_validator("discount_pct")
    @classmethod
    def validate_discount_pct(cls, value: float) -> float:
        if value < 0 or value > 100:
            raise ValueError("discount_pct must be between 0 and 100")
        return value


class Event(BaseModel):
    """Represents an immutable event in the digital twin event stream."""

    event_id: str = Field(default_factory=lambda: str(uuid4()))
    tenant_id: str = "default-tenant"
    store_id: str
    event_type: str
    entity_type: str
    entity_id: str
    payload: dict[str, Any] = Field(default_factory=dict)
    source: str = "ingestion"
    occurred_at: datetime = Field(default_factory=_utc_now)
    idempotency_key: str | None = None
    version: int = 1

    def resolved_idempotency_key(self) -> str:
        """Returns a deterministic idempotency key for event deduplication."""
        return self.idempotency_key or self.event_id
