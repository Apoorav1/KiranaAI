from __future__ import annotations

from uuid import uuid4

from sqlalchemy import Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.database import Base, TimestampMixin


class Promotion(TimestampMixin, Base):
    __tablename__ = "promotions"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    promotion_code: Mapped[str] = mapped_column(String(16), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(255))
    department_id: Mapped[str | None] = mapped_column(String(16), default=None)
    promotion_type: Mapped[str] = mapped_column(String(64), default="Percentage Off")
    discount_percentage: Mapped[float] = mapped_column(Float(), default=0.0)
    start_date: Mapped[str] = mapped_column(String(16))
    end_date: Mapped[str] = mapped_column(String(16))
    applicable_stores: Mapped[str | None] = mapped_column(String(255), default=None)
    status: Mapped[str] = mapped_column(String(32), default="Active")
