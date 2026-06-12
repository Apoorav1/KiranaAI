"""State engine foundation for Grocery Digital Twin Sprint 0."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Callable

from pydantic import BaseModel, Field

from app.digital_twin.domain import Customer, Event, InventoryItem, Product, Promotion, Sale, Store, Vendor


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


Reducer = Callable[["DigitalTwinState", Event], None]


class DigitalTwinState(BaseModel):
    """In-memory representation of current twin state."""

    store: Store | None = None
    products: dict[str, Product] = Field(default_factory=dict)
    inventory: dict[str, InventoryItem] = Field(default_factory=dict)
    vendors: dict[str, Vendor] = Field(default_factory=dict)
    customers: dict[str, Customer] = Field(default_factory=dict)
    promotions: dict[str, Promotion] = Field(default_factory=dict)
    sales: dict[str, Sale] = Field(default_factory=dict)
    event_ids: list[str] = Field(default_factory=list)
    updated_at: datetime = Field(default_factory=_utc_now)


class StateEngine:
    """Maintains current and historical state snapshots with reducer hooks."""

    def __init__(self) -> None:
        self._state = DigitalTwinState()
        self._snapshots: list[DigitalTwinState] = []
        self._reducers: dict[str, list[Reducer]] = {}

    def get_state(self) -> DigitalTwinState:
        """Returns a copy of the current state."""
        return self._state.model_copy(deep=True)

    def snapshot(self) -> DigitalTwinState:
        """Stores and returns a snapshot of the current state."""
        snap = self._state.model_copy(deep=True)
        self._snapshots.append(snap)
        return snap

    def snapshots(self) -> list[DigitalTwinState]:
        """Returns all state snapshots in chronological order."""
        return [snapshot.model_copy(deep=True) for snapshot in self._snapshots]

    def register_reducer(self, event_type: str, reducer: Reducer) -> None:
        """Registers reducer functions by event type."""
        self._reducers.setdefault(event_type, []).append(reducer)

    def apply_event(self, event: Event) -> DigitalTwinState:
        """Applies an event to the current state through registered reducers."""
        reducers = self._reducers.get(event.event_type, [])
        for reducer in reducers:
            reducer(self._state, event)

        self._state.event_ids.append(event.event_id)
        self._state.updated_at = _utc_now()
        return self.get_state()

    def set_store(self, store: Store) -> None:
        """Sets the active store for this state engine instance."""
        self._state.store = store
        self._state.updated_at = _utc_now()

    def upsert_product(self, product: Product) -> None:
        """Adds or updates a product in current state."""
        self._state.products[product.product_id] = product
        self._state.updated_at = _utc_now()

    def upsert_inventory_item(self, item: InventoryItem) -> None:
        """Adds or updates inventory position for a product."""
        self._state.inventory[item.inventory_item_id] = item
        self._state.updated_at = _utc_now()

    def upsert_vendor(self, vendor: Vendor) -> None:
        """Adds or updates a vendor."""
        self._state.vendors[vendor.vendor_id] = vendor
        self._state.updated_at = _utc_now()

    def upsert_customer(self, customer: Customer) -> None:
        """Adds or updates a customer."""
        self._state.customers[customer.customer_id] = customer
        self._state.updated_at = _utc_now()

    def upsert_promotion(self, promotion: Promotion) -> None:
        """Adds or updates a promotion."""
        self._state.promotions[promotion.promotion_id] = promotion
        self._state.updated_at = _utc_now()

    def record_sale(self, sale: Sale) -> None:
        """Stores a completed sale in state."""
        self._state.sales[sale.sale_id] = sale
        self._state.updated_at = _utc_now()

