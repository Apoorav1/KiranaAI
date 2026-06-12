# KiranaAI Backend

FastAPI backend for KiranaAI: the Sprint 0 Grocery Digital Twin foundation plus
the Sprint 1 core agent runtime.

## Highlights
- Pydantic domain models for store, product, inventory, vendor, customer, basket, sale, promotion, and event
- append-only event framework with idempotency, applied to twin state through default reducers
- ingestion framework skeleton with source/parser/sink contracts
- eight agents (store manager, demand forecast, inventory, procurement, merchandising, marketing, financial, customer) running the think → decide → reflect → evaluate → learn pipeline
- message bus with direct/broadcast/discussion/escalation messages and SQL-persisted history
- memory foundation: private SQL agent memory, Redis shared namespaces, Qdrant long-term memory (in-process fallbacks when infra is absent)
- replenishment / daily-ops / promotion workflows with a sequential fallback when LangGraph is not installed
- demo store seeded on startup (5 products, 2 suppliers, stock positions)

## Quick start (full stack)
```bash
cd backend
cp .env.example .env
docker compose up --build
```

## Quick start (local, no infrastructure)
```bash
cd backend
DATABASE_URL=sqlite+aiosqlite:///./dev.db uvicorn app.main:app --reload
```
Redis, Qdrant, and Neo4j are optional locally — the runtime degrades to
in-process fallbacks.

App endpoints:
- API docs: `http://localhost:8000/docs`
- Agent card: `http://localhost:8000/.well-known/agent-card.json`

Digital twin endpoints:
- `GET /api/digital-twin/health`
- `GET /api/digital-twin/domains`
- `GET /api/digital-twin/domains/{domain_name}`
- `POST /api/digital-twin/domains/{domain_name}/bootstrap`
- `GET /api/digital-twin/ingestion/sources`
- `POST /api/digital-twin/ingestion/sources`
- `POST /api/digital-twin/ingestion/sources/{source_name}/ingest`
- `GET|POST /api/digital-twin/events`
- `GET /api/digital-twin/state`

Agent runtime endpoints:
- `GET|POST /api/agents`
- `GET /api/agents/{agent_id}/conversations`
- `GET|POST /api/debates`, `GET /api/debates/{session_id}`
- `POST /api/debates/{session_id}/advance`, `POST /api/debates/festival-plan`
- `GET|POST /api/decisions`
- `GET|POST /api/inventory`
- `GET|POST /api/orders`
- `GET /api/evaluations`
- `GET /api/knowledge`
- `WS /ws/agents`

## Environment
All runtime configuration lives in `.env`.

## Testing
```bash
python -m pytest
```

Tests run on SQLite via `aiosqlite`; no external services are needed. The
pytest configuration enforces an 80% coverage floor across the digital twin
foundation and the agent runtime modules.
