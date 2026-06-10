from __future__ import annotations

from uuid import uuid4

from sqlalchemy import Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.database import Base, TimestampMixin


class Transaction(TimestampMixin, Base):
    __tablename__ = "transactions"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    transaction_code: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    transaction_date: Mapped[str] = mapped_column(String(16), index=True)
    transaction_time: Mapped[str] = mapped_column(String(16))
    store_id: Mapped[str] = mapped_column(String(16), index=True)
    customer_id: Mapped[str | None] = mapped_column(String(16), default=None, index=True)
    total_items: Mapped[int] = mapped_column(Integer(), default=0)
    subtotal: Mapped[float] = mapped_column(Float(), default=0.0)
    tax: Mapped[float] = mapped_column(Float(), default=0.0)
    total: Mapped[float] = mapped_column(Float(), default=0.0)
    payment_method: Mapped[str | None] = mapped_column(String(32), default=None)
    discount_applied: Mapped[str] = mapped_column(String(8), default="False")
    cashier_employee_id: Mapped[str | None] = mapped_column(String(16), default=None)

    items = relationship("TransactionItem", back_populates="transaction", cascade="all, delete-orphan")


class TransactionItem(TimestampMixin, Base):
    __tablename__ = "transaction_items"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    item_code: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    transaction_code: Mapped[str] = mapped_column(String(32), index=True)
    product_id: Mapped[str] = mapped_column(String(16), index=True)
    quantity: Mapped[int] = mapped_column(Integer(), default=1)
    unit_price: Mapped[float] = mapped_column(Float(), default=0.0)
    line_total: Mapped[float] = mapped_column(Float(), default=0.0)
    discount_amount: Mapped[float] = mapped_column(Float(), default=0.0)

    transaction = relationship(
        "Transaction",
        back_populates="items",
        primaryjoin="TransactionItem.transaction_code == Transaction.transaction_code",
        foreign_keys=[transaction_code],
        viewonly=True,
    )
