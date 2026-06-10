from __future__ import annotations

from uuid import uuid4

from sqlalchemy import Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.models.database import Base, TimestampMixin


class Store(TimestampMixin, Base):
    __tablename__ = "stores"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    store_code: Mapped[str] = mapped_column(String(16), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(255))
    address: Mapped[str] = mapped_column(String(255))
    city: Mapped[str] = mapped_column(String(64))
    state: Mapped[str] = mapped_column(String(4))
    zip_code: Mapped[str] = mapped_column(String(10))
    neighborhood: Mapped[str | None] = mapped_column(String(128), default=None)
    phone: Mapped[str | None] = mapped_column(String(32), default=None)
    sqft: Mapped[int] = mapped_column(Integer(), default=0)
    opened_date: Mapped[str | None] = mapped_column(String(16), default=None)
    manager_employee_id: Mapped[str | None] = mapped_column(String(16), default=None)
    latitude: Mapped[float] = mapped_column(Float(), default=0.0)
    longitude: Mapped[float] = mapped_column(Float(), default=0.0)
    operating_hours: Mapped[str | None] = mapped_column(String(32), default=None)
