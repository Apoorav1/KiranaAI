from __future__ import annotations

from uuid import uuid4

from sqlalchemy import Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.database import Base, TimestampMixin


class PurchaseOrder(TimestampMixin, Base):
    __tablename__ = "purchase_orders"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    po_code: Mapped[str] = mapped_column(String(16), unique=True, index=True)
    store_id: Mapped[str] = mapped_column(String(16), index=True)
    supplier_id: Mapped[str] = mapped_column(String(16), index=True)
    order_date: Mapped[str] = mapped_column(String(16))
    expected_delivery_date: Mapped[str | None] = mapped_column(String(16), default=None)
    actual_delivery_date: Mapped[str | None] = mapped_column(String(16), default=None)
    status: Mapped[str] = mapped_column(String(32), default="Pending")
    total_amount: Mapped[float] = mapped_column(Float(), default=0.0)
    payment_terms: Mapped[str | None] = mapped_column(String(32), default=None)


class PurchaseOrderItem(TimestampMixin, Base):
    __tablename__ = "purchase_order_items"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    poi_code: Mapped[str] = mapped_column(String(16), unique=True, index=True)
    po_code: Mapped[str] = mapped_column(String(16), index=True)
    product_id: Mapped[str] = mapped_column(String(16), index=True)
    quantity_ordered: Mapped[int] = mapped_column(Integer(), default=0)
    quantity_received: Mapped[int] = mapped_column(Integer(), default=0)
    unit_cost: Mapped[float] = mapped_column(Float(), default=0.0)
    line_total: Mapped[float] = mapped_column(Float(), default=0.0)
