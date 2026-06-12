# KiranaAI Backend

Sprint 0 FastAPI foundation for the Grocery Digital Twin.

## Highlights
- foundation-only runtime (no agents, no simulation logic)
- Pydantic domain models for store, product, inventory, vendor, customer, basket, sale, promotion, and event
- append-only event framework with idempotency
- ingestion framework skeleton with source/parser/sink contracts
- in-memory digital twin state engine with reducer hooks
- test coverage for Sprint 0 modules

## Quick start
```bash
cd backend
cp .env.example .env
docker compose up --build
```

App endpoints:
- API docs: `http://localhost:8000/docs`
- Agent card: `http://localhost:8000/.well-known/agent-card.json`

Foundation endpoints:
- `GET /api/digital-twin/health`
- `GET /api/digital-twin/domains`
- `GET /api/digital-twin/domains/{domain_name}`
- `POST /api/digital-twin/domains/{domain_name}/bootstrap`
- `GET /api/digital-twin/ingestion/sources`
- `POST /api/digital-twin/ingestion/sources`
- `POST /api/digital-twin/ingestion/sources/{source_name}/ingest`
- `GET|POST /api/digital-twin/events`
- `GET /api/digital-twin/state`

## Environment
All runtime configuration lives in `.env`.

## Testing
```bash
python -m pytest
```

The pytest configuration enforces an 80% coverage floor for Sprint 0 foundation
modules only.
