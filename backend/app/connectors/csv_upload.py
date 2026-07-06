"""CSV / Excel-export upload connector.

Unlike the other connectors this one is fed data directly (the API endpoint
parses the uploaded file and calls :meth:`load_rows`), so it works with real
customer files today — only the delivery mechanism (manual upload versus SFTP
drop or object-storage trigger) changes in production.
"""

from __future__ import annotations

import csv
import io
from typing import Any

from app.connectors.base import BaseConnector, ConnectionTestResult, ConnectorField, ConnectorSpec

_SALES_COLUMNS = {"sku", "quantity"}


class CsvUploadConnector(BaseConnector):
    """Ingests rows from an uploaded CSV file."""

    spec = ConnectorSpec(
        type_id="csv-upload",
        name="CSV / Excel upload",
        category="file",
        mode="batch",
        description="Upload exports from billing software, khata apps, or spreadsheets. Sales columns (sku, quantity) are auto-detected.",
        config_fields=[
            ConnectorField(key="filename", label="File name", required=False, placeholder="sales_export.csv"),
        ],
        mock=False,
    )

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self._rows: list[dict[str, Any]] = []

    @staticmethod
    def parse_csv(content: str) -> list[dict[str, Any]]:
        """Parses CSV text into a list of row dicts with normalized headers."""
        reader = csv.DictReader(io.StringIO(content))
        rows = []
        for row in reader:
            rows.append({(key or "").strip().lower(): (value or "").strip() for key, value in row.items()})
        return rows

    def load_rows(self, rows: list[dict[str, Any]]) -> None:
        self._rows = rows

    async def test_connection(self) -> ConnectionTestResult:
        if not self._rows:
            return ConnectionTestResult(ok=False, message="No file uploaded yet")
        return ConnectionTestResult(ok=True, message=f"{len(self._rows)} rows parsed", latency_ms=4)

    async def fetch_records(self) -> list[dict[str, Any]]:
        records = []
        for index, row in enumerate(self._rows):
            is_sale = _SALES_COLUMNS.issubset(row.keys())
            records.append(
                {
                    "event_type": "sale.recorded" if is_sale else "record.imported",
                    "entity_type": "sale" if is_sale else "record",
                    "entity_id": f"{self.instance_id}-row-{self._sync_count}-{index}",
                    "payload": row,
                }
            )
        return records
