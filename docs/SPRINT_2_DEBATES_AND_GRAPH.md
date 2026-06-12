# Sprint 2: Extended Agents, Debates, and Knowledge Graph

Sprint 2 activates the debate framework, populates the knowledge graph, and
delivers the festival planning demo on the backend. The Next.js frontend
scaffold builds and renders all Mission Control pages from mock data; live API
binding is the remaining frontend work.

## Scope Delivered (Backend)

- `DebateManager` wired into the application lifespan and exposed via API:
  - `GET /api/debates` — list debate sessions
  - `GET /api/debates/{session_id}` — session with full transcript
  - `POST /api/debates` — start a debate
  - `POST /api/debates/{session_id}/advance` — advance the stage state machine
    (proposal → challenge → counter → risk → consensus → approval)
  - `POST /api/debates/festival-plan` — run the festival planning workflow
- knowledge graph populated on startup from the relational catalog
  (`app/graph_sync.py`): Product and Supplier nodes, `SUPPLIES` /
  `SUPPLIED_BY` edges derived from `Supplier.catalog`,
- graph-informed recommendations: the festival workflow resolves supplier
  candidates from the knowledge graph when none are provided, feeding
  procurement's supplier selection,
- festival planning workflow (`app/workflows/festival_planning.py`):
  store manager opens the debate; demand forecast, inventory, procurement,
  and financial advance it stage by stage; marketing contributes the campaign;
  the consensus trade plan is persisted as a `Decision` row
  (`decision_type="trade_plan"`) with the debate transcript as evidence —
  closing the Sprint 1 carry-over on decision persistence,
- Neo4j and in-memory fallback graph queries now return one shape
  (`relation`, `target`, edge properties).

## Demo Scenario

"Festival week planning combines forecast, inventory, procurement, finance,
and marketing into one approved trade plan."

```
POST /api/debates/festival-plan
{"festival": "Diwali", "product_sku": "MILK-500"}
```

Response: the approved debate transcript (6 stages, 5 agents), the trade plan
(forecast, reorder quantity, purchase order from the graph-resolved supplier,
finance verdict, marketing campaign), and the persisted decision id.

## Acceptance Criteria Status

- multi-agent scenario with ≥4 agents in one flow — ✔ festival plan uses 6
- debate transcripts visible in UI — backend API ready; UI still on mock data
- operators can inspect decision evidence — ✔ transcript stored on the Decision
- graph queries inform at least one recommendation — ✔ procurement suppliers

## Validation

```bash
cd backend
python -m pytest        # 80 tests, coverage gate 80% (actual ~93%)

cd ../frontend
npm install && npm run build
```

## Remaining for Sprint 2 Completion / Sprint 3

- bind frontend stores (`src/store/*.ts`) to the live API instead of
  `src/lib/mock-data.ts`; the contracts to consume are `/api/agents`,
  `/api/debates`, `/api/decisions`, `/api/inventory`, `/api/evaluations`,
  `/api/knowledge`, and `WS /ws/agents`,
- frontend websocket client uses socket.io but the backend exposes a plain
  WebSocket at `/ws/agents` — switch the client to native WebSocket,
- debate stages are advanced programmatically; agent-generated challenges and
  counters need model-routed `_decide` implementations (Sprint 3),
- human approval flow on persisted trade plans (Sprint 3 scope).
