"""
Digital Twin API Router — exposes the twin state, KPIs, and analytics endpoints.
"""

from __future__ import annotations

from dataclasses import asdict

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.database import get_db_session
from app.digital_twin.service import DigitalTwinService

router = APIRouter(prefix="/digital-twin", tags=["Digital Twin"])


def _get_service(session: AsyncSession = Depends(get_db_session)) -> DigitalTwinService:
    return DigitalTwinService(session)


@router.get("/state", summary="Full digital twin state snapshot")
async def get_twin_state(service: DigitalTwinService = Depends(_get_service)):
    """Returns the full digital twin state including all store snapshots and aggregate KPIs."""
    state = await service.get_twin_state()
    return asdict(state)


@router.get("/stores/{store_code}/inventory", summary="Inventory health for a store")
async def get_inventory_health(
    store_code: str,
    service: DigitalTwinService = Depends(_get_service),
):
    """Returns inventory health metrics: stockout rate, low-stock items, total value."""
    health = await service.get_inventory_health(store_code)
    if health.total_skus == 0:
        raise HTTPException(status_code=404, detail=f"No inventory found for store {store_code}")
    return asdict(health)


@router.get("/stores/{store_code}/sales", summary="Sales analytics for a store")
async def get_sales_analytics(
    store_code: str,
    days: int = Query(30, ge=1, le=365, description="Lookback period in days"),
    service: DigitalTwinService = Depends(_get_service),
):
    """Returns sales analytics: revenue, top products, department breakdown, payment methods."""
    analytics = await service.get_sales_analytics(store_code, days)
    if analytics.total_transactions == 0:
        raise HTTPException(status_code=404, detail=f"No transactions found for store {store_code}")
    return asdict(analytics)


@router.get("/suppliers", summary="Supplier performance metrics")
async def get_supplier_metrics(service: DigitalTwinService = Depends(_get_service)):
    """Returns supplier metrics: spend, on-time delivery rate, order counts."""
    metrics = await service.get_supplier_metrics()
    return [asdict(m) for m in metrics]


@router.get("/customers/segments", summary="Customer segmentation by loyalty tier")
async def get_customer_segments(service: DigitalTwinService = Depends(_get_service)):
    """Returns customer counts and average spend by loyalty tier."""
    return await service.get_customer_segments()
