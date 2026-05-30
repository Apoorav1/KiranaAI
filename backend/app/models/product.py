from __future__ import annotations

from uuid import uuid4

from sqlalchemy import JSON, Float, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.database import Base, TimestampMixin


class Product(TimestampMixin, Base):
    __tablename__ = "products"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    sku: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(Text(), default=None)
    category: Mapped[str | None] = mapped_column(String(128), default=None)
    brand: Mapped[str | None] = mapped_column(String(128), default=None)
    unit_of_measure: Mapped[str] = mapped_column(String(32), default="unit")
    price: Mapped[float] = mapped_column(Float(), default=0.0)
    cost: Mapped[float] = mapped_column(Float(), default=0.0)
    reorder_point: Mapped[float] = mapped_column(Float(), default=0.0)
    reorder_quantity: Mapped[float] = mapped_column(Float(), default=0.0)
    metadata_json: Mapped[dict] = mapped_column(JSON(), default=dict)

    inventory_items = relationship("InventoryItem", back_populates="product", cascade="all, delete-orphan")
    orders = relationship("Order", back_populates="product")
