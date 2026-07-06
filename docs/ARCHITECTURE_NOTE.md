# Architecture Note — KiranaAI as an Out-of-the-Box Solution

*Written 2026-07-05. Companion to `docs/CONNECTORS.md` and the README.*

## 1. Current architecture (what exists)

Two deployable units, both runnable with zero external infrastructure:

- **Backend** (`backend/`, FastAPI + Python 3.12): a multi-agent runtime — 8
  specialized agents on a message bus with a debate framework — layered on a
  digital-twin foundation (Pydantic domain models, append-only `EventService`,
  `StateEngine` with reducers, ingestion framework, ontology/knowledge-graph
  sync). PostgreSQL/Redis/Qdrant/Neo4j are optional; everything degrades to
  SQLite and in-process fallbacks. 87 tests, ~93% coverage.
- **Frontend** (`frontend/`, Next.js 14 + Tailwind + Zustand): a 17-page
  "Mission Control" SaaS surface (Command Center, Agents, Debates, Knowledge
  Graph, Inventory, Decisions, Evaluations…). It currently runs in **demo
  mode** on simulated data (`src/lib/mock-data.ts`, `src/lib/connector-data.ts`),
  which makes it deployable as a static-ish site with no backend.

## 2. Out-of-the-box product architecture (what this iteration adds)

The packaged-product framing is: **connect data → digital twin updates →
agents reason → owner approves actions**. Two pieces were added to complete
that loop for a customer-facing demo:

```
Customer systems                    KiranaAI
┌──────────────┐   ┌──────────────────────────────────────────────┐
│ POS API      │──▶│ Connector layer (app/connectors/)             │
│ CSV exports  │──▶│  BaseConnector → normalized Events            │
│ IoT sensors  │──▶│        │                                      │
│ ERP database │──▶│        ▼                                      │
└──────────────┘   │ EventService (append-only, idempotent)        │
                   │        ▼                                      │
                   │ StateEngine → Digital Twin → Agent society    │
                   │        ▼                                      │
                   │ Decisions + alerts → human approval → action  │
                   └──────────────────────────────────────────────┘
```

- **Guided onboarding** (`/onboarding`): store profile → source selection →
  simulated connection tests → live first-ingestion feed → handoff to the
  Command Center. First-time visitors to `/` land here (localStorage flag).
- **Data Sources hub** (`/connectors`): connected-source cards with sync
  status, a live sensor telemetry stream with threshold alerting, CSV upload
  that parses real files in the browser, a connector catalog with config
  forms, and an ingestion activity log.

## 3. Connector model

See `docs/CONNECTORS.md` for the full contract. The essentials:

- One interface (`BaseConnector`: `spec`, `test_connection`, `fetch_records`)
  for all sources; records normalize into digital-twin `Event`s with
  idempotency keys, tagged with their originating connector.
- Mock connectors (REST API, sensor stream, SQL database) generate believable
  data behind the *real* interface; the CSV connector already processes real
  files. Swapping a mock for a live integration changes only that one class.
- The connector catalog is data (`ConnectorSpec` with typed config fields,
  secret marking), so the setup UI renders new connectors automatically.

## 4. Hosting model

| Path | What runs | When to use |
|------|-----------|-------------|
| **Vercel (or any Node host), frontend only** | Next.js app in demo mode — all connectors and data simulated in-browser | Customer/investor demos; zero infrastructure |
| **Docker Compose** (`backend/docker-compose.yml`) | Full stack: FastAPI + Postgres + Redis + Neo4j + Qdrant | Pilot deployments, integration development |
| **Lightweight local** | Backend on SQLite + in-process fallbacks, frontend `npm run dev` | Development; one command per side |

The frontend's API client points at `NEXT_PUBLIC_API_URL`; the demo runs
without it. Backend needs no env vars to start in SQLite mode
(`DATABASE_URL=sqlite+aiosqlite:///./kirana.db`).

## 5. Future real-integration path

1. **Frontend → backend binding**: replace the Zustand mock stores with calls
   to the existing REST contract (`/api/connectors`, `/api/agents`,
   `/api/decisions`, …) — the shapes already mirror each other. The WebSocket
   client needs to move from socket.io to native WS (`/ws/agents`).
2. **Real connectors**: implement `test_connection`/`fetch_records` against
   live systems (POS REST paging, MQTT subscription, read-only SQL/CDC),
   register in `CONNECTOR_TYPES`. Add scheduled syncs (APScheduler/Celery
   beat) for batch sources.
3. **Persistence**: connector instances are in-memory today (fine for demo);
   promote to a SQLAlchemy model + encrypted secret storage for production.
4. **Model routing**: agents' `_decide` methods are heuristic stubs; the
   model-router scaffolding exists to route them to Claude/GPT/local models.
5. **Multi-tenancy**: domain models already carry `tenant_id`; onboarding
   would create a tenant + store instead of a localStorage flag.

## 6. Assumptions made

- Demo believability was prioritized over backend completeness (per brief):
  the hosted demo is the frontend in demo mode; the backend connector
  framework is real, tested, and exercises the same contract the UI mimics.
- Connector instance state is per-process; restarts re-seed two demo
  connectors so a fresh install always looks alive.
- Indian kirana retail is the demo vertical (₹, SKUs, festivals), matching
  the existing seed data and product thesis.
