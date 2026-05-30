from __future__ import annotations

from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import get_settings
from app.models.inventory import InventoryItem
from app.models.product import Product
from app.models.database import get_db_session

router = APIRouter(prefix="/inventory", tags=["inventory"])


class InventoryUpsertRequest(BaseModel):
    product_id: str | None = None
    sku: str | None = None
    name: str | None = None
    quantity_on_hand: float
    reserved_quantity: float = 0.0
    safety_stock: float = 0.0
    reorder_point: float = 0.0
    forecast_daily_demand: float = 0.0
    store_id: str | None = None
    metadata_json: dict = Field(default_factory=dict)


@router.get("")
async def list_inventory(session: AsyncSession = Depends(get_db_session)) -> list[dict]:
    rows = (await session.execute(select(InventoryItem))).scalars().all()
    return [
        {
            "id": row.id,
            "store_id": row.store_id,
            "product_id": row.product_id,
            "quantity_on_hand": row.quantity_on_hand,
            "reserved_quantity": row.reserved_quantity,
            "safety_stock": row.safety_stock,
            "reorder_point": row.reorder_point,
            "forecast_daily_demand": row.forecast_daily_demand,
        }
        for row in rows
    ]


@router.post("")
async def upsert_inventory(payload: InventoryUpsertRequest, session: AsyncSession = Depends(get_db_session)) -> dict:
    settings = get_settings()
    product = None
    if payload.product_id:
        product = await session.get(Product, payload.product_id)
    elif payload.sku:
        product = (await session.execute(select(Product).where(Product.sku == payload.sku))).scalar_one_or_none()
    if product is None:
        if not payload.sku or not payload.name:
            raise HTTPException(status_code=400, detail="sku and name are required when creating a new product")
        product = Product(sku=payload.sku, name=payload.name)
        session.add(product)
        await session.flush()

    store_id = payload.store_id or settings.default_store_id
    stmt = select(InventoryItem).where(InventoryItem.store_id == store_id, InventoryItem.product_id == product.id)
    item = (await session.execute(stmt)).scalar_one_or_none()
    if item is None:
        item = InventoryItem(store_id=store_id, product_id=product.id)
        session.add(item)
    item.quantity_on_hand = payload.quantity_on_hand
    item.reserved_quantity = payload.reserved_quantity
    item.safety_stock = payload.safety_stock
    item.reorder_point = payload.reorder_point
    item.forecast_daily_demand = payload.forecast_daily_demand
    item.metadata_json = payload.metadata_json
    item.last_counted_at = datetime.now(timezone.utc)
    await session.commit()
    await session.refresh(item)
    return {"id": item.id, "product_id": item.product_id, "store_id": item.store_id, "quantity_on_hand": item.quantity_on_hand}
