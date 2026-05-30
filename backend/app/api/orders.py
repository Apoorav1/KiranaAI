from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.database import get_db_session
from app.models.order import Order, OrderStatus
from app.models.product import Product
from app.models.supplier import Supplier

router = APIRouter(prefix="/orders", tags=["orders"])


class OrderRequest(BaseModel):
    product_id: str | None = None
    sku: str | None = None
    supplier_id: str | None = None
    supplier_code: str | None = None
    quantity: float
    unit_cost: float
    expected_delivery_at: datetime | None = None
    requested_by_agent: str = "procurement"
    notes: str | None = None


@router.get("")
async def list_orders(session: AsyncSession = Depends(get_db_session)) -> list[dict]:
    rows = (await session.execute(select(Order))).scalars().all()
    return [
        {
            "id": row.id,
            "order_number": row.order_number,
            "status": row.status.value,
            "quantity": row.quantity,
            "total_cost": row.total_cost,
            "supplier_id": row.supplier_id,
            "product_id": row.product_id,
        }
        for row in rows
    ]


@router.post("")
async def create_order(payload: OrderRequest, session: AsyncSession = Depends(get_db_session)) -> dict:
    product = await session.get(Product, payload.product_id) if payload.product_id else None
    if product is None and payload.sku:
        product = (await session.execute(select(Product).where(Product.sku == payload.sku))).scalar_one_or_none()
    supplier = await session.get(Supplier, payload.supplier_id) if payload.supplier_id else None
    if supplier is None and payload.supplier_code:
        supplier = (await session.execute(select(Supplier).where(Supplier.supplier_code == payload.supplier_code))).scalar_one_or_none()
    if product is None or supplier is None:
        raise HTTPException(status_code=400, detail="Valid product and supplier are required")
    order = Order(
        order_number=f"PO-{uuid4().hex[:10].upper()}",
        product_id=product.id,
        supplier_id=supplier.id,
        quantity=payload.quantity,
        unit_cost=payload.unit_cost,
        total_cost=round(payload.quantity * payload.unit_cost, 2),
        status=OrderStatus.submitted,
        expected_delivery_at=payload.expected_delivery_at or datetime.now(timezone.utc),
        requested_by_agent=payload.requested_by_agent,
        notes=payload.notes,
    )
    session.add(order)
    await session.commit()
    await session.refresh(order)
    return {"id": order.id, "order_number": order.order_number, "status": order.status.value, "total_cost": order.total_cost}
