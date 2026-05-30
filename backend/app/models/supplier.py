from __future__ import annotations

from uuid import uuid4

from sqlalchemy import JSON, Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.database import Base, TimestampMixin


class Supplier(TimestampMixin, Base):
    __tablename__ = "suppliers"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    supplier_code: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(255))
    email: Mapped[str | None] = mapped_column(String(255), default=None)
    phone: Mapped[str | None] = mapped_column(String(32), default=None)
    lead_time_days: Mapped[int] = mapped_column(Integer(), default=2)
    payment_terms: Mapped[str] = mapped_column(String(128), default="Net 7")
    rating: Mapped[float] = mapped_column(Float(), default=4.0)
    catalog: Mapped[dict] = mapped_column(JSON(), default=dict)

    orders = relationship("Order", back_populates="supplier")
