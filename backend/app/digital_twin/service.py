"""
Digital Twin Service — computes live KPIs and state snapshots for each store.
Queries the database to produce a virtual mirror of the physical retail operations.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from sqlalchemy import func, text
from sqlalchemy.ext.asyncio import AsyncSession


@dataclass
class StoreSnapshot:
    store_code: str
    store_name: str
    neighborhood: str
    sqft: int
    total_products: int = 0
    total_inventory_units: float = 0.0
    low_stock_items: int = 0
    out_of_stock_items: int = 0
    total_employees: int = 0
    active_promotions: int = 0


@dataclass
class InventoryHealth:
    store_code: str
    total_skus: int = 0
    total_units: float = 0.0
    total_value: float = 0.0
    out_of_stock_count: int = 0
    low_stock_count: int = 0
    overstocked_count: int = 0
    stockout_rate_pct: float = 0.0
    avg_days_of_supply: float = 0.0
    top_low_stock: list[dict] = field(default_factory=list)


@dataclass
class SalesAnalytics:
    store_code: str
    period: str
    total_transactions: int = 0
    total_revenue: float = 0.0
    avg_basket_size: float = 0.0
    avg_transaction_value: float = 0.0
    top_products: list[dict] = field(default_factory=list)
    revenue_by_department: list[dict] = field(default_factory=list)
    payment_method_breakdown: list[dict] = field(default_factory=list)


@dataclass
class SupplierMetrics:
    supplier_code: str
    supplier_name: str
    total_orders: int = 0
    total_spend: float = 0.0
    on_time_delivery_pct: float = 0.0
    avg_order_value: float = 0.0
    rating: float = 0.0


@dataclass
class DigitalTwinState:
    """Full snapshot of the digital twin at a point in time."""
    timestamp: str
    stores: list[StoreSnapshot] = field(default_factory=list)
    total_products: int = 0
    total_customers: int = 0
    total_transactions: int = 0
    total_revenue: float = 0.0
    total_suppliers: int = 0
    total_purchase_orders: int = 0


class DigitalTwinService:
    """Queries the DB to produce real-time digital twin state and KPIs."""

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_twin_state(self) -> DigitalTwinState:
        s = self.session
        state = DigitalTwinState(timestamp=datetime.utcnow().isoformat())

        # Aggregate counts
        result = await s.execute(text("SELECT COUNT(*) FROM products"))
        state.total_products = result.scalar() or 0

        result = await s.execute(text("SELECT COUNT(*) FROM customers"))
        state.total_customers = result.scalar() or 0

        result = await s.execute(text("SELECT COUNT(*) FROM transactions"))
        state.total_transactions = result.scalar() or 0

        result = await s.execute(text("SELECT COALESCE(SUM(total), 0) FROM transactions"))
        state.total_revenue = round(result.scalar() or 0, 2)

        result = await s.execute(text("SELECT COUNT(*) FROM suppliers"))
        state.total_suppliers = result.scalar() or 0

        result = await s.execute(text("SELECT COUNT(*) FROM purchase_orders"))
        state.total_purchase_orders = result.scalar() or 0

        # Per-store snapshots
        stores_result = await s.execute(text(
            "SELECT store_code, name, neighborhood, sqft FROM stores ORDER BY store_code"
        ))
        for row in stores_result:
            snap = StoreSnapshot(
                store_code=row.store_code,
                store_name=row.name,
                neighborhood=row.neighborhood or "",
                sqft=row.sqft,
            )
            # Inventory for this store
            inv = await s.execute(text(
                "SELECT COUNT(*) as cnt, COALESCE(SUM(quantity_on_hand), 0) as units "
                "FROM inventory_items WHERE store_id = :sid"
            ), {"sid": row.store_code})
            inv_row = inv.one()
            snap.total_products = inv_row.cnt
            snap.total_inventory_units = round(inv_row.units, 1)

            oos = await s.execute(text(
                "SELECT COUNT(*) FROM inventory_items WHERE store_id = :sid AND quantity_on_hand <= 0"
            ), {"sid": row.store_code})
            snap.out_of_stock_items = oos.scalar() or 0

            low = await s.execute(text(
                "SELECT COUNT(*) FROM inventory_items WHERE store_id = :sid AND quantity_on_hand > 0 AND quantity_on_hand <= 10"
            ), {"sid": row.store_code})
            snap.low_stock_items = low.scalar() or 0

            emp = await s.execute(text(
                "SELECT COUNT(*) FROM employees WHERE store_id = :sid"
            ), {"sid": row.store_code})
            snap.total_employees = emp.scalar() or 0

            state.stores.append(snap)

        return state

    async def get_inventory_health(self, store_code: str) -> InventoryHealth:
        s = self.session
        health = InventoryHealth(store_code=store_code)

        result = await s.execute(text("""
            SELECT
                COUNT(*) as total_skus,
                COALESCE(SUM(i.quantity_on_hand), 0) as total_units,
                COALESCE(SUM(i.quantity_on_hand * p.cost), 0) as total_value,
                COUNT(*) FILTER (WHERE i.quantity_on_hand <= 0) as oos,
                COUNT(*) FILTER (WHERE i.quantity_on_hand > 0 AND i.quantity_on_hand <= 10) as low,
                COUNT(*) FILTER (WHERE i.quantity_on_hand > p.reorder_quantity * 2) as over
            FROM inventory_items i
            JOIN products p ON i.product_id = p.sku
            WHERE i.store_id = :sid
        """), {"sid": store_code})
        row = result.one()
        health.total_skus = row.total_skus
        health.total_units = round(row.total_units, 1)
        health.total_value = round(row.total_value, 2)
        health.out_of_stock_count = row.oos
        health.low_stock_count = row.low
        health.overstocked_count = row.over
        health.stockout_rate_pct = round(
            (row.oos / row.total_skus * 100) if row.total_skus > 0 else 0, 2
        )

        # Top 10 low-stock items
        low_stock = await s.execute(text("""
            SELECT i.product_id, p.name, i.quantity_on_hand, p.reorder_point
            FROM inventory_items i
            JOIN products p ON i.product_id = p.sku
            WHERE i.store_id = :sid AND i.quantity_on_hand <= p.reorder_point AND i.quantity_on_hand > 0
            ORDER BY i.quantity_on_hand ASC
            LIMIT 10
        """), {"sid": store_code})
        health.top_low_stock = [
            {"sku": r.product_id, "name": r.name, "on_hand": r.quantity_on_hand, "reorder_point": r.reorder_point}
            for r in low_stock
        ]

        return health

    async def get_sales_analytics(self, store_code: str, days: int = 30) -> SalesAnalytics:
        s = self.session
        analytics = SalesAnalytics(store_code=store_code, period=f"last_{days}_days")

        result = await s.execute(text("""
            SELECT
                COUNT(*) as txn_count,
                COALESCE(SUM(total), 0) as revenue,
                COALESCE(AVG(total_items), 0) as avg_basket,
                COALESCE(AVG(total), 0) as avg_value
            FROM transactions
            WHERE store_id = :sid
        """), {"sid": store_code})
        row = result.one()
        analytics.total_transactions = row.txn_count
        analytics.total_revenue = round(row.revenue, 2)
        analytics.avg_basket_size = round(row.avg_basket, 1)
        analytics.avg_transaction_value = round(row.avg_value, 2)

        # Top 10 products by revenue
        top = await s.execute(text("""
            SELECT ti.product_id, p.name,
                   SUM(ti.line_total) as revenue,
                   SUM(ti.quantity) as units_sold
            FROM transaction_items ti
            JOIN transactions t ON ti.transaction_code = t.transaction_code
            JOIN products p ON ti.product_id = p.sku
            WHERE t.store_id = :sid
            GROUP BY ti.product_id, p.name
            ORDER BY revenue DESC
            LIMIT 10
        """), {"sid": store_code})
        analytics.top_products = [
            {"sku": r.product_id, "name": r.name, "revenue": round(r.revenue, 2), "units_sold": r.units_sold}
            for r in top
        ]

        # Revenue by department
        dept = await s.execute(text("""
            SELECT p.category as department,
                   SUM(ti.line_total) as revenue
            FROM transaction_items ti
            JOIN transactions t ON ti.transaction_code = t.transaction_code
            JOIN products p ON ti.product_id = p.sku
            WHERE t.store_id = :sid
            GROUP BY p.category
            ORDER BY revenue DESC
        """), {"sid": store_code})
        analytics.revenue_by_department = [
            {"department": r.department, "revenue": round(r.revenue, 2)} for r in dept
        ]

        # Payment method breakdown
        pay = await s.execute(text("""
            SELECT payment_method, COUNT(*) as count, SUM(total) as revenue
            FROM transactions
            WHERE store_id = :sid AND payment_method IS NOT NULL
            GROUP BY payment_method
            ORDER BY revenue DESC
        """), {"sid": store_code})
        analytics.payment_method_breakdown = [
            {"method": r.payment_method, "count": r.count, "revenue": round(r.revenue, 2)} for r in pay
        ]

        return analytics

    async def get_supplier_metrics(self) -> list[SupplierMetrics]:
        s = self.session
        result = await s.execute(text("""
            SELECT
                sup.supplier_code,
                sup.name as supplier_name,
                sup.rating,
                COUNT(po.id) as total_orders,
                COALESCE(SUM(po.total_amount), 0) as total_spend,
                COALESCE(AVG(po.total_amount), 0) as avg_order_value,
                COALESCE(
                    COUNT(*) FILTER (WHERE po.actual_delivery_date <= po.expected_delivery_date)
                    * 100.0 / NULLIF(COUNT(*), 0),
                    0
                ) as on_time_pct
            FROM suppliers sup
            LEFT JOIN purchase_orders po ON sup.supplier_code = po.supplier_id
            GROUP BY sup.supplier_code, sup.name, sup.rating
            ORDER BY total_spend DESC
        """))
        return [
            SupplierMetrics(
                supplier_code=r.supplier_code,
                supplier_name=r.supplier_name,
                total_orders=r.total_orders,
                total_spend=round(r.total_spend, 2),
                avg_order_value=round(r.avg_order_value, 2),
                on_time_delivery_pct=round(r.on_time_pct, 1),
                rating=r.rating,
            )
            for r in result
        ]

    async def get_customer_segments(self) -> list[dict]:
        s = self.session
        result = await s.execute(text("""
            SELECT
                loyalty_tier,
                COUNT(*) as customer_count,
                COALESCE(AVG(t.total), 0) as avg_spend
            FROM customers c
            LEFT JOIN transactions t ON c.customer_code = t.customer_id
            GROUP BY loyalty_tier
            ORDER BY customer_count DESC
        """))
        return [
            {"tier": r.loyalty_tier, "count": r.customer_count, "avg_spend": round(r.avg_spend, 2)}
            for r in result
        ]
