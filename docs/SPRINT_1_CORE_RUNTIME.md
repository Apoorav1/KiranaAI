# Sprint 1: Core Agent Runtime

Sprint 1 wires the agent runtime into the running application on top of the
Sprint 0 digital twin foundation.

## Scope Delivered

- `BaseAgent` execution pipeline (think → decide → reflect → evaluate → learn)
  active for all eight agents through the default registry,
- message bus with direct messages, broadcasts, discussion rooms, escalations,
  and SQL-persisted message history,
- memory foundation: private SQL-backed agent memory, Redis-backed shared
  memory namespaces, Qdrant-backed long-term memory — each with in-process
  fallbacks when infrastructure is unavailable,
- five-level evaluation service persisting scores per agent decision,
- replenishment, daily-ops, and promotion workflows (LangGraph when installed,
  sequential fallback otherwise),
- default state-engine reducers for `sale_occurred` and `inventory_adjusted`
  (Sprint 0 carry-over), with all published events now applied to twin state,
- SQLAlchemy data model created on startup and seeded with one demo store
  (5 products, 2 suppliers, stock positions),
- agent/decision/inventory/order/evaluation/knowledge API endpoints mounted,
- Docker Compose health checks and ordered startup,
- 44 new tests; coverage gate (80%) now also spans agents, communication,
  memory, workflows, tools, and evaluation modules.

## API Endpoints (Added in Sprint 1)

- `GET /api/agents` — agent cards for all registered agents
- `POST /api/agents` — trigger an agent or a store-manager workflow
- `GET /api/agents/{agent_id}/conversations` — persisted message history
- `GET|POST /api/decisions` — submit and review decisions
- `GET|POST /api/inventory` — inventory positions and upserts
- `GET|POST /api/orders` — purchase orders against the seeded catalog
- `GET /api/evaluations` — per-decision evaluation scores
- `GET /api/knowledge` — knowledge graph neighbor queries
- `WS /ws/agents` — live agent message stream

## Demo Scenario

"Demand spike on milk triggers forecast refresh and replenishment
recommendation."

```
POST /api/agents
{
  "agent_id": "store_manager",
  "task": "replenish milk",
  "context": {
    "workflow": "replenishment",
    "sales_history": [...rising MILK-500 quantities...],
    "quantity_on_hand": 22, "safety_stock": 15, "lead_time_days": 1,
    "suppliers": [...], "product": {"id": "...", "cost": 24.0},
    "price": 28.0, "cost": 24.0, "cash_available": 10000
  }
}
```

The response contains the refreshed forecast, a positive reorder quantity, a
drafted purchase order from the best-rated supplier, and the finance verdict.
Covered end-to-end by `tests/agents/test_replenishment_workflow.py` and
`tests/agents/test_agents_api.py`.

## Validation

```bash
cd backend
python -m pytest
```

Tests run against SQLite (`aiosqlite`); no external services are required.
Redis/Qdrant/Neo4j degrade to in-process fallbacks when unreachable.

## Architectural Concerns for Sprint 2

- Agent decisions are heuristic stubs; Sprint 2 should route `_decide` through
  the model router with prompt contracts.
- The debate framework (`app/communication/debate.py`) exists but is not yet
  exercised by any workflow or endpoint.
- Knowledge graph writes happen nowhere yet; Sprint 2 should populate
  suppliers/products/decisions and surface graph-informed recommendations.
- Replenishment results are returned but not persisted as `Decision` rows
  automatically; closing that loop belongs with the approval flow work.
- Frontend is still a placeholder; Mission Control consumes `/api/agents`,
  `/api/decisions`, and `/ws/agents`.
