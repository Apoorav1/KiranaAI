from __future__ import annotations

from uuid import uuid4

from sqlalchemy import Float, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.database import Base, TimestampMixin


class Employee(TimestampMixin, Base):
    __tablename__ = "employees"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    employee_code: Mapped[str] = mapped_column(String(16), unique=True, index=True)
    first_name: Mapped[str] = mapped_column(String(128))
    last_name: Mapped[str] = mapped_column(String(128))
    email: Mapped[str | None] = mapped_column(String(255), default=None)
    phone: Mapped[str | None] = mapped_column(String(32), default=None)
    store_id: Mapped[str] = mapped_column(String(16), index=True)
    department_id: Mapped[str | None] = mapped_column(String(16), default=None)
    role: Mapped[str] = mapped_column(String(64), default="Associate")
    hire_date: Mapped[str | None] = mapped_column(String(16), default=None)
    annual_salary: Mapped[float] = mapped_column(Float(), default=0.0)
    employment_type: Mapped[str] = mapped_column(String(32), default="Full-Time")
