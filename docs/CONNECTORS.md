# Connector Framework

KiranaAI ingests customer data through a modular connector layer at
`backend/app/connectors/`. Every source — cloud POS APIs, CSV exports, IoT
sensors, enterprise databases — implements the same small contract, so mock
connectors used in the demo can be replaced by real integrations without
touching anything downstream.

## The contract

A connector is a subclass of `BaseConnector` (`app/connectors/base.py`) with:

| Member | Purpose |
|--------|---------|
| `spec: ConnectorSpec` | Catalog metadata: `type_id`, display name, category (`api` / `file` / `sensor` / `database` / `manual`), mode (`batch` / `stream`), description, and the config fields the customer must provide (fields can be marked `secret`). |
| `async test_connection() -> ConnectionTestResult` | Verifies reachability/credentials before any data moves. Called on creation and on demand. |
| `async fetch_records() -> list[dict]` | Returns a batch of raw records. Each record carries `event_type`, `entity_type`, `entity_id`, and `payload`. |
| `to_events(records)` (inherited) | Converts records into digital-twin `Event` objects, tagged `source="connector:{type_id}:{instance_id}"` with per-sync idempotency keys. |

Records become append-only events in the `EventService`, which fans out to the
`StateEngine` reducers and (through the twin) to the agent society. Unknown
event types are stored but ignored by reducers, so new connectors can ship
before reducers exist for their data.

## Built-in connectors

| Type ID | Class | What it simulates | Real implementation would |
|---------|-------|-------------------|---------------------------|
| `rest-api` | `MockRestApiConnector` | POS/commerce sales transactions | Page through the configured REST endpoint with auth headers |
| `csv-upload` | `CsvUploadConnector` | — (parses real uploaded CSVs today) | Same parsing; delivery via SFTP drop or object-storage trigger |
| `sensor-stream` | `SensorStreamConnector` | Temperature / footfall / shelf-weight readings | Subscribe to MQTT topics or gateway webhooks |
| `sql-database` | `MockDatabaseConnector` | ERP/WMS inventory snapshot | Read-only `SELECT` or CDC against the configured table |

## API surface

All under `/api/connectors`:

- `GET /catalog` — available connector types and their config schemas (drives the setup UI)
- `GET /` — configured instances (secrets redacted)
- `POST /` — create an instance; runs `test_connection` and stores status
- `POST /{id}/test` — re-run the connection test
- `POST /{id}/sync` — fetch a batch and publish events
- `POST /upload` — JSON body `{name, filename, content}` with raw CSV text; parses, creates a `csv-upload` instance, and syncs immediately
- `DELETE /{id}` — remove an instance
- `GET /activity` — recent events that originated from any connector

## Adding a new connector

1. Create `app/connectors/my_source.py`:

```python
from app.connectors.base import BaseConnector, ConnectionTestResult, ConnectorField, ConnectorSpec

class MySourceConnector(BaseConnector):
    spec = ConnectorSpec(
        type_id="my-source",
        name="My Source",
        category="api",
        mode="batch",
        description="What the customer sees in the catalog.",
        config_fields=[
            ConnectorField(key="endpoint", label="Endpoint"),
            ConnectorField(key="token", label="Token", secret=True),
        ],
        mock=False,
    )

    async def test_connection(self) -> ConnectionTestResult:
        ...  # reach the real system with self.config

    async def fetch_records(self) -> list[dict]:
        ...  # return [{"event_type": ..., "entity_type": ..., "entity_id": ..., "payload": {...}}]
```

2. Register it in `CONNECTOR_TYPES` in `app/connectors/service.py`.
3. (Optional) Add a reducer in `app/digital_twin/state_engine/reducers.py` if the
   new event types should mutate twin state.
4. Add a catalog entry to `frontend/src/lib/connector-data.ts` so the demo UI
   shows it (the UI reads the backend catalog when running live).
5. Add a test in `backend/tests/connectors/`.

That's the whole surface — connectors never talk to agents, storage, or the
API layer directly.
