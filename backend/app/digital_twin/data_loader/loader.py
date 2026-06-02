"""Data Loader — reads GroceryDataset.csv and RetailTransactions to create twin entities."""

from __future__ import annotations

import csv
import logging
from pathlib import Path
from typing import Any

from app.digital_twin.entity_factory.factory import EntityFactory
from app.digital_twin.entity_factory.twin_entity import TwinEntity
from app.digital_twin.event_service.service import EventService

logger = logging.getLogger(__name__)

# Resolve the Data/ directory relative to the repo root
_REPO_ROOT = Path(__file__).resolve().parents[4]  # backend/app/digital_twin/data_loader -> repo root
_DATA_DIR = _REPO_ROOT / "Data"


class DataLoader:
    """Loads real datasets from the Data/ folder into the Digital Twin.

    Supports:
    - GroceryDataset.csv → product entities
    - RetailTransactions_data_Kaggle.csv → sales events & customer entities
    - FoodData_Central → nutrition metadata (future)
    """

    def __init__(
        self,
        entity_factory: EntityFactory,
        event_service: EventService,
        data_dir: Path | None = None,
    ) -> None:
        self._entity_factory = entity_factory
        self._event_service = event_service
        self._data_dir = data_dir or _DATA_DIR

    @property
    def available_datasets(self) -> list[dict[str, str]]:
        """List available dataset files."""
        results = []
        for name, path in self._dataset_paths.items():
            results.append({
                "name": name,
                "path": str(path),
                "exists": path.exists(),
                "size_mb": f"{path.stat().st_size / (1024*1024):.1f}" if path.exists() else "0",
            })
        return results

    @property
    def _dataset_paths(self) -> dict[str, Path]:
        return {
            "grocery_products": self._data_dir / "GroceryDataset.csv",
            "retail_transactions": self._data_dir / "RetailTransactions_data_Kaggle.csv",
        }

    async def load_grocery_products(self, limit: int = 100) -> list[TwinEntity]:
        """Load products from GroceryDataset.csv into twin entities.

        Args:
            limit: Max number of products to load (default 100, dataset has ~5K).

        Returns:
            List of created TwinEntity instances.
        """
        csv_path = self._dataset_paths["grocery_products"]
        if not csv_path.exists():
            logger.warning("GroceryDataset.csv not found at %s", csv_path)
            return []

        entities: list[TwinEntity] = []
        with open(csv_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for i, row in enumerate(reader):
                if i >= limit:
                    break

                price = _parse_price(row.get("Price", ""))
                entity = self._entity_factory.create(
                    entity_type="product",
                    domain="grocery",
                    entity_id=f"prod-{i+1:04d}",
                    state={
                        "name": row.get("Title", "").strip()[:120],
                        "category": row.get("Sub Category", "").strip(),
                        "price": price,
                        "discount": row.get("Discount", "No Discount").strip(),
                        "rating": row.get("Rating", "").strip()[:50],
                        "currency": row.get("Currency", "$").strip(),
                    },
                    metadata={
                        "source": "GroceryDataset.csv",
                        "row_index": i,
                    },
                )
                entities.append(entity)

        logger.info("Loaded %d product entities from GroceryDataset.csv", len(entities))
        return entities

    async def load_retail_transactions(self, limit: int = 500) -> dict[str, Any]:
        """Load transactions from RetailTransactions_data_Kaggle.csv.

        Creates customer entities and emits sale_occurred events.

        Args:
            limit: Max transactions to process (default 500, dataset has millions).

        Returns:
            Summary of loaded data.
        """
        csv_path = self._dataset_paths["retail_transactions"]
        if not csv_path.exists():
            logger.warning("RetailTransactions not found at %s", csv_path)
            return {"customers": 0, "transactions": 0}

        customers_seen: dict[str, TwinEntity] = {}
        transaction_count = 0

        with open(csv_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for i, row in enumerate(reader):
                if i >= limit:
                    break

                customer_name = row.get("Customer_Name", "").strip()
                if not customer_name:
                    continue

                # Create customer entity if new
                if customer_name not in customers_seen:
                    cust_id = f"cust-{len(customers_seen)+1:04d}"
                    entity = self._entity_factory.create(
                        entity_type="customer",
                        domain="grocery",
                        entity_id=cust_id,
                        state={
                            "name": customer_name,
                            "city": row.get("City", "").strip(),
                            "category": row.get("Customer_Category", "").strip(),
                            "preferred_payment": row.get("Payment_Method", "").strip(),
                        },
                        metadata={"source": "RetailTransactions_data_Kaggle.csv"},
                    )
                    customers_seen[customer_name] = entity

                # Emit sale event
                event = EventService.create_event(
                    event_type="sale_occurred",
                    entity_id=customers_seen[customer_name].id,
                    entity_type="customer",
                    domain="grocery",
                    payload={
                        "transaction_id": row.get("Transaction_ID", ""),
                        "date": row.get("Date", ""),
                        "products": row.get("Product", ""),
                        "total_items": _parse_int(row.get("Total_Items", "0")),
                        "total_cost": _parse_float(row.get("Total_Cost", "0")),
                        "payment_method": row.get("Payment_Method", ""),
                        "store_type": row.get("Store_Type", ""),
                        "discount_applied": row.get("Discount_Applied", "").upper() == "TRUE",
                        "season": row.get("Season", ""),
                        "promotion": row.get("Promotion", ""),
                    },
                    source="RetailTransactions_data_Kaggle.csv",
                )
                await self._event_service.emit(event)
                transaction_count += 1

        logger.info(
            "Loaded %d customers, %d transactions from RetailTransactions",
            len(customers_seen), transaction_count,
        )
        return {
            "customers": len(customers_seen),
            "transactions": transaction_count,
        }

    async def load_all(self, product_limit: int = 100, transaction_limit: int = 500) -> dict[str, Any]:
        """Load all available datasets."""
        products = await self.load_grocery_products(limit=product_limit)
        tx_summary = await self.load_retail_transactions(limit=transaction_limit)
        return {
            "products_loaded": len(products),
            **tx_summary,
        }


def _parse_price(raw: str) -> float:
    """Parse price strings like '$56.99 ' into floats."""
    cleaned = raw.strip().replace("$", "").replace(",", "")
    try:
        return float(cleaned)
    except (ValueError, TypeError):
        return 0.0


def _parse_float(raw: str) -> float:
    try:
        return float(raw.strip())
    except (ValueError, TypeError):
        return 0.0


def _parse_int(raw: str) -> int:
    try:
        return int(raw.strip())
    except (ValueError, TypeError):
        return 0
