"""
Load all 12 synthetic CSVs into the PostgreSQL database to hydrate the digital twin.

Usage:
    python -m app.digital_twin.load_data
"""

from __future__ import annotations

import asyncio
import csv
from pathlib import Path
from uuid import uuid4

from sqlalchemy import text

from app.models.database import AsyncSessionLocal, Base, engine

DATA_DIR = Path(__file__).resolve().parents[2] / ".." / "Data" / "SyntheticData"

_identity = lambda x: x  # noqa: E731
_float = lambda x: float(x) if x else 0.0  # noqa: E731
_int = lambda x: int(float(x)) if x else 0  # noqa: E731
_nullable = lambda x: x if x else None  # noqa: E731


CSV_CONFIGS: list[dict] = [
    {
        "file": "stores.csv",
        "table": "stores",
        "mapping": {
            "store_id": ("store_code", _identity),
            "store_name": ("name", _identity),
            "address": ("address", _identity),
            "city": ("city", _identity),
            "state": ("state", _identity),
            "zip_code": ("zip_code", _identity),
            "neighborhood": ("neighborhood", _nullable),
            "phone": ("phone", _nullable),
            "sqft": ("sqft", _int),
            "opened_date": ("opened_date", _nullable),
            "manager_employee_id": ("manager_employee_id", _nullable),
            "latitude": ("latitude", _float),
            "longitude": ("longitude", _float),
            "operating_hours": ("operating_hours", _nullable),
        },
    },
    {
        "file": "departments.csv",
        "table": "departments",
        "mapping": {
            "department_id": ("department_code", _identity),
            "department_name": ("name", _identity),
            "description": ("description", _nullable),
            "aisle_number": ("aisle_number", _int),
        },
    },
    {
        "file": "suppliers.csv",
        "table": "suppliers",
        "mapping": {
            "supplier_id": ("supplier_code", _identity),
            "supplier_name": ("name", _identity),
            "email": ("email", _nullable),
            "contact_phone": ("phone", _nullable),
            "payment_terms": ("payment_terms", _identity),
            "reliability_rating": ("rating", _float),
        },
    },
    {
        "file": "products.csv",
        "table": "products",
        "mapping": {
            "product_id": ("sku", _identity),
            "product_name": ("name", _identity),
            "department_name": ("category", _nullable),
            "unit_of_measure": ("unit_of_measure", _identity),
            "unit_cost": ("cost", _float),
            "unit_price": ("price", _float),
            "reorder_point": ("reorder_point", _float),
            "reorder_quantity": ("reorder_quantity", _float),
        },
    },
    {
        "file": "employees.csv",
        "table": "employees",
        "mapping": {
            "employee_id": ("employee_code", _identity),
            "first_name": ("first_name", _identity),
            "last_name": ("last_name", _identity),
            "email": ("email", _nullable),
            "phone": ("phone", _nullable),
            "store_id": ("store_id", _identity),
            "department_id": ("department_id", _nullable),
            "role": ("role", _identity),
            "hire_date": ("hire_date", _nullable),
            "annual_salary": ("annual_salary", _float),
            "employment_type": ("employment_type", _identity),
        },
    },
    {
        "file": "customers.csv",
        "table": "customers",
        "mapping": {
            "customer_id": ("customer_code", _identity),
            "first_name": ("name", _identity),  # placeholder, overridden below
            "email": ("email", _nullable),
            "phone": ("phone", _nullable),
            "loyalty_tier": ("loyalty_tier", _identity),
        },
    },
    {
        "file": "inventory.csv",
        "table": "inventory_items",
        "mapping": {
            "inventory_id": ("id", _identity),
            "store_id": ("store_id", _identity),
            "product_id": ("product_id", _identity),
            "quantity_on_hand": ("quantity_on_hand", _float),
            "quantity_on_order": ("reserved_quantity", _float),
        },
    },
    {
        "file": "transactions.csv",
        "table": "transactions",
        "mapping": {
            "transaction_id": ("transaction_code", _identity),
            "transaction_date": ("transaction_date", _identity),
            "transaction_time": ("transaction_time", _identity),
            "store_id": ("store_id", _identity),
            "customer_id": ("customer_id", _nullable),
            "total_items": ("total_items", _int),
            "subtotal": ("subtotal", _float),
            "tax": ("tax", _float),
            "total": ("total", _float),
            "payment_method": ("payment_method", _nullable),
            "discount_applied": ("discount_applied", _identity),
            "cashier_employee_id": ("cashier_employee_id", _nullable),
        },
    },
    {
        "file": "transaction_items.csv",
        "table": "transaction_items",
        "mapping": {
            "item_id": ("item_code", _identity),
            "transaction_id": ("transaction_code", _identity),
            "product_id": ("product_id", _identity),
            "quantity": ("quantity", _int),
            "unit_price": ("unit_price", _float),
            "line_total": ("line_total", _float),
            "discount_amount": ("discount_amount", _float),
        },
    },
    {
        "file": "promotions.csv",
        "table": "promotions",
        "mapping": {
            "promotion_id": ("promotion_code", _identity),
            "promotion_name": ("name", _identity),
            "department_id": ("department_id", _nullable),
            "promotion_type": ("promotion_type", _identity),
            "discount_percentage": ("discount_percentage", _float),
            "start_date": ("start_date", _identity),
            "end_date": ("end_date", _identity),
            "applicable_stores": ("applicable_stores", _nullable),
            "status": ("status", _identity),
        },
    },
    {
        "file": "purchase_orders.csv",
        "table": "purchase_orders",
        "mapping": {
            "purchase_order_id": ("po_code", _identity),
            "store_id": ("store_id", _identity),
            "supplier_id": ("supplier_id", _identity),
            "order_date": ("order_date", _identity),
            "expected_delivery_date": ("expected_delivery_date", _nullable),
            "actual_delivery_date": ("actual_delivery_date", _nullable),
            "status": ("status", _identity),
            "total_amount": ("total_amount", _float),
            "payment_terms": ("payment_terms", _nullable),
        },
    },
    {
        "file": "purchase_order_items.csv",
        "table": "purchase_order_items",
        "mapping": {
            "po_item_id": ("poi_code", _identity),
            "purchase_order_id": ("po_code", _identity),
            "product_id": ("product_id", _identity),
            "quantity_ordered": ("quantity_ordered", _int),
            "quantity_received": ("quantity_received", _int),
            "unit_cost": ("unit_cost", _float),
            "line_total": ("line_total", _float),
        },
    },
]


def _read_csv(filepath: Path) -> list[dict]:
    with open(filepath, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _transform_row(row: dict, mapping: dict, table: str) -> dict:
    result: dict = {"id": str(uuid4())}
    for csv_col, (db_col, converter) in mapping.items():
        value = row.get(csv_col, "")
        result[db_col] = converter(value)
    # Combine first + last name for customers
    if table == "customers":
        first = row.get("first_name", "")
        last = row.get("last_name", "")
        result["name"] = f"{first} {last}".strip()
    # inventory_items: use CSV id directly
    if table == "inventory_items":
        result["id"] = row.get("inventory_id", str(uuid4()))
    return result


BATCH_SIZE = 500


async def load_all(drop_existing: bool = True) -> dict[str, int]:
    """Load all CSV data into the database. Returns {table: row_count}."""
    import app.models  # noqa: F401

    if drop_existing:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)
            await conn.run_sync(Base.metadata.create_all)
        print("  [OK] Recreated all tables")

    counts: dict[str, int] = {}

    for config in CSV_CONFIGS:
        filepath = DATA_DIR / config["file"]
        if not filepath.exists():
            print(f"  [SKIP] {config['file']} not found at {filepath}")
            continue

        rows = _read_csv(filepath)
        table = config["table"]
        mapping = config["mapping"]
        db_rows = [_transform_row(r, mapping, table) for r in rows]

        async with AsyncSessionLocal() as session:
            for i in range(0, len(db_rows), BATCH_SIZE):
                batch = db_rows[i : i + BATCH_SIZE]
                cols = batch[0].keys()
                col_str = ", ".join(cols)
                val_str = ", ".join(f":{c}" for c in cols)
                stmt = text(f"INSERT INTO {table} ({col_str}) VALUES ({val_str})")
                await session.execute(stmt, batch)
            await session.commit()

        counts[table] = len(db_rows)
        print(f"  [OK] {table}: {len(db_rows)} rows loaded from {config['file']}")

    return counts


async def main():
    print("=" * 60)
    print("KiranaAI Digital Twin — Loading Synthetic Data")
    print("=" * 60)
    print(f"Data directory: {DATA_DIR}")
    counts = await load_all()
    print("=" * 60)
    total = sum(counts.values())
    print(f"Total: {total} rows across {len(counts)} tables")
    print("Digital twin data loaded successfully!")


if __name__ == "__main__":
    asyncio.run(main())
