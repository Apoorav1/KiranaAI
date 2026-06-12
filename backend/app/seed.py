"""Demo seed data for a single kirana store (Sprint 1)."""

from __future__ import annotations

import logging

from sqlalchemy import select
from sqlalchemy.ext.asyncio import async_sessionmaker

from app.config import Settings
from app.models.inventory import InventoryItem
from app.models.product import Product
from app.models.supplier import Supplier

logger = logging.getLogger(__name__)

DEMO_PRODUCTS = [
    {"sku": "MILK-500", "name": "Toned Milk 500ml", "category": "dairy", "price": 28.0, "cost": 24.0, "reorder_point": 40.0, "reorder_quantity": 60.0},
    {"sku": "BREAD-400", "name": "Whole Wheat Bread 400g", "category": "bakery", "price": 45.0, "cost": 36.0, "reorder_point": 15.0, "reorder_quantity": 25.0},
    {"sku": "EGGS-12", "name": "Eggs Tray of 12", "category": "dairy", "price": 84.0, "cost": 70.0, "reorder_point": 20.0, "reorder_quantity": 30.0},
    {"sku": "RICE-5KG", "name": "Sona Masoori Rice 5kg", "category": "staples", "price": 420.0, "cost": 360.0, "reorder_point": 8.0, "reorder_quantity": 12.0},
    {"sku": "OIL-1L", "name": "Sunflower Oil 1L", "category": "staples", "price": 145.0, "cost": 122.0, "reorder_point": 10.0, "reorder_quantity": 18.0},
]

DEMO_SUPPLIERS = [
    {
        "supplier_code": "SUP-DAIRY",
        "name": "City Dairy Distributors",
        "lead_time_days": 1,
        "rating": 4.6,
        "payment_terms": "Net 7",
        "catalog": {"skus": ["MILK-500", "EGGS-12", "BREAD-400"]},
    },
    {
        "supplier_code": "SUP-FMCG",
        "name": "Mahalaxmi FMCG Wholesale",
        "lead_time_days": 3,
        "rating": 4.1,
        "payment_terms": "Net 15",
        "catalog": {"skus": ["BREAD-400", "RICE-5KG", "OIL-1L"]},
    },
]

DEMO_STOCK = {
    "MILK-500": {"quantity_on_hand": 22.0, "safety_stock": 15.0, "forecast_daily_demand": 35.0},
    "BREAD-400": {"quantity_on_hand": 18.0, "safety_stock": 6.0, "forecast_daily_demand": 12.0},
    "EGGS-12": {"quantity_on_hand": 25.0, "safety_stock": 8.0, "forecast_daily_demand": 10.0},
    "RICE-5KG": {"quantity_on_hand": 14.0, "safety_stock": 4.0, "forecast_daily_demand": 3.0},
    "OIL-1L": {"quantity_on_hand": 16.0, "safety_stock": 5.0, "forecast_daily_demand": 4.0},
}


async def seed_demo_data(session_factory: async_sessionmaker, settings: Settings) -> bool:
    """Seeds one store's catalog, suppliers, and stock. Returns False when data already exists."""
    async with session_factory() as session:
        existing = (await session.execute(select(Product).limit(1))).scalar_one_or_none()
        if existing is not None:
            return False

        products = [Product(**spec) for spec in DEMO_PRODUCTS]
        suppliers = [Supplier(**spec) for spec in DEMO_SUPPLIERS]
        session.add_all(products + suppliers)
        await session.flush()

        for product in products:
            stock = DEMO_STOCK[product.sku]
            session.add(
                InventoryItem(
                    store_id=settings.default_store_id,
                    product_id=product.id,
                    reorder_point=product.reorder_point,
                    **stock,
                )
            )
        await session.commit()
    logger.info("Seeded demo data for store %s", settings.default_store_id)
    return True
