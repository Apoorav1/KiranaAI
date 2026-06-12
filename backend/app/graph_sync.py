"""Synchronizes the relational catalog into the knowledge graph (Sprint 2)."""

from __future__ import annotations

import logging

from sqlalchemy import select
from sqlalchemy.ext.asyncio import async_sessionmaker

from app.memory import KnowledgeGraph
from app.models.product import Product
from app.models.supplier import Supplier

logger = logging.getLogger(__name__)


async def sync_catalog_to_graph(session_factory: async_sessionmaker, graph: KnowledgeGraph) -> int:
    """Loads products and suppliers into the graph with supply relationships.

    Returns the number of supply edges created. Edges are written in both
    directions so product-centric queries can discover supplier candidates.
    """
    async with session_factory() as session:
        products = (await session.execute(select(Product))).scalars().all()
        suppliers = (await session.execute(select(Supplier))).scalars().all()

    products_by_sku = {product.sku: product for product in products}

    for product in products:
        await graph.add_entity(
            product.sku,
            "Product",
            {"name": product.name, "category": product.category, "price": product.price, "cost": product.cost},
        )

    edges = 0
    for supplier in suppliers:
        await graph.add_entity(
            supplier.supplier_code,
            "Supplier",
            {"name": supplier.name, "rating": supplier.rating, "lead_time_days": supplier.lead_time_days},
        )
        for sku in (supplier.catalog or {}).get("skus", []):
            if sku not in products_by_sku:
                continue
            supply_props = {
                "supplier_id": supplier.id,
                "supplier_name": supplier.name,
                "rating": supplier.rating,
                "lead_time_days": supplier.lead_time_days,
            }
            await graph.relate(supplier.supplier_code, "SUPPLIES", sku, {"lead_time_days": supplier.lead_time_days})
            await graph.relate(sku, "SUPPLIED_BY", supplier.supplier_code, supply_props)
            edges += 2

    logger.info("Knowledge graph synced: %d products, %d suppliers, %d edges", len(products), len(suppliers), edges)
    return edges


async def supplier_candidates_from_graph(graph: KnowledgeGraph, product_sku: str) -> list[dict]:
    """Returns supplier option dicts for a product, shaped for `select_supplier`."""
    neighbors = await graph.query_neighbors(product_sku)
    return [
        {
            "id": neighbor.get("supplier_id") or neighbor.get("target") or neighbor.get("target_id"),
            "name": neighbor.get("supplier_name", neighbor.get("target", "unknown")),
            "rating": float(neighbor.get("rating", 0.0)),
            "lead_time_days": int(neighbor.get("lead_time_days", 7)),
            "supplier_code": neighbor.get("target") or neighbor.get("target_id"),
        }
        for neighbor in neighbors
        if neighbor.get("relation") == "SUPPLIED_BY"
    ]
