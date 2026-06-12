# Sprint 0: Grocery Digital Twin Foundation

Sprint 0 establishes interfaces and baseline runtime wiring for the grocery digital twin.

## Scope Delivered

- repository structure for digital twin foundation modules,
- FastAPI application skeleton with foundation endpoints,
- Pydantic domain models for core grocery entities,
- ingestion framework contracts and in-memory implementation,
- append-only event framework with idempotency,
- digital twin state engine skeleton with reducer hooks,
- unit and API tests for foundation behavior,
- pytest coverage gate scoped to Sprint 0 foundation modules.

## Out of Scope (Deferred)

- simulation logic,
- agent orchestration,
- model routing execution,
- omniverse integration,
- OpenClaw runtime integration.

## Implemented Foundation Modules

```
backend/app/digital_twin/
├── domain/
│   ├── __init__.py
│   └── models.py
├── ingestion/
│   ├── __init__.py
│   ├── base.py
│   └── framework.py
├── event_service/
│   └── service.py
├── state_engine/
│   └── engine.py
├── ontology/
│   └── builder.py
└── api/
    └── router.py
```

## API Endpoints (Foundation)

- `GET /api/digital-twin/health`
- `GET /api/digital-twin/domains`
- `GET /api/digital-twin/domains/{domain_name}`
- `POST /api/digital-twin/domains/{domain_name}/bootstrap`
- `GET /api/digital-twin/ingestion/sources`
- `POST /api/digital-twin/ingestion/sources`
- `POST /api/digital-twin/ingestion/sources/{source_name}/ingest`
- `GET /api/digital-twin/events`
- `POST /api/digital-twin/events`
- `GET /api/digital-twin/state`

## Validation

Sprint 0 validation is intentionally limited to in-memory contracts and API
smoke tests. The backend test command is:

```bash
cd backend
python -m pytest
```

Coverage is configured in `backend/pyproject.toml` and targets the Sprint 0
foundation modules only:

- `app.digital_twin.domain`
- `app.digital_twin.ingestion`
- `app.digital_twin.event_service`
- `app.digital_twin.state_engine`
- `app.digital_twin.ontology`
- `app.digital_twin.domain_registry`
- `app.digital_twin.api`

The configured minimum is 80%.

## Architectural Concerns for Sprint 1

- Persistence is still in-memory; Sprint 1 should bind events and current state
  to PostgreSQL without changing the domain contracts.
- Event reducer registration is available but no default reducers are installed.
  Sprint 1 should add explicit reducers for sales and inventory adjustments.
- API state is process-local; multi-process deployment needs shared persistence
  before production use.
- Future architecture modules for agents, simulation, model routing, memory, and
  graph services remain out of Sprint 0 execution scope.
