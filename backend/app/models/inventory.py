from __future__ import annotations

from datetime import datetime
from uuid import uuid4

from sqlalchemy import JSON, DateTime, Float, ForeignKey, Index, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.database import Base, TimestampMixin


class InventoryItem(TimestampMixin, Base):
    __tablename__ = "inventory_items"
    __table_args__ = (Index("ix_inventory_store_product", "store_id", "product_id", unique=True),)

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    store_id: Mapped[str] = mapped_column(String(64), index=True)
    product_id: Mapped[str] = mapped_column(ForeignKey("products.id"), index=True)
    quantity_on_hand: Mapped[float] = mapped_column(Float(), default=0.0)
    reserved_quantity: Mapped[float] = mapped_column(Float(), default=0.0)
    safety_stock: Mapped[float] = mapped_column(Float(), default=0.0)
    reorder_point: Mapped[float] = mapped_column(Float(), default=0.0)
    forecast_daily_demand: Mapped[float] = mapped_column(Float(), default=0.0)
    last_counted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), default=None)
    metadata_json: Mapped[dict] = mapped_column(JSON(), default=dict)

    product = relationship("Product", back_populates="inventory_items")
