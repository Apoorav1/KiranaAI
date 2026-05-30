from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from uuid import uuid4

from sqlalchemy import DateTime, Enum, Float, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.database import Base, TimestampMixin


class OrderStatus(StrEnum):
    draft = "draft"
    submitted = "submitted"
    approved = "approved"
    rejected = "rejected"
    fulfilled = "fulfilled"


class Order(TimestampMixin, Base):
    __tablename__ = "orders"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    order_number: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    supplier_id: Mapped[str] = mapped_column(ForeignKey("suppliers.id"))
    product_id: Mapped[str] = mapped_column(ForeignKey("products.id"))
    status: Mapped[OrderStatus] = mapped_column(Enum(OrderStatus), default=OrderStatus.draft)
    quantity: Mapped[float] = mapped_column(Float(), default=0.0)
    unit_cost: Mapped[float] = mapped_column(Float(), default=0.0)
    total_cost: Mapped[float] = mapped_column(Float(), default=0.0)
    expected_delivery_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), default=None)
    requested_by_agent: Mapped[str] = mapped_column(String(64), default="procurement")
    approved_decision_id: Mapped[str | None] = mapped_column(ForeignKey("decisions.id"), default=None)
    notes: Mapped[str | None] = mapped_column(Text(), default=None)

    supplier = relationship("Supplier", back_populates="orders")
    product = relationship("Product", back_populates="orders")
    decision = relationship("Decision", back_populates="orders")
