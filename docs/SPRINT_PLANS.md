# KiranaAI Sprint Plans

This roadmap breaks the first six weeks into three focused two-week sprints. The plan assumes a small founding engineering team shipping an end-to-end single-store product first.

## Sprint 0 (Week 0): Digital Twin Foundation

Status: complete as foundation-only scaffolding.

### Objective

Establish architecture-aligned interfaces and scaffolding for the grocery digital twin before agent and simulation behavior.

### Scope

- FastAPI foundation routing,
- Pydantic domain entities,
- ingestion framework interfaces,
- append-only event framework,
- in-memory state engine skeleton,
- unit tests and API smoke tests,
- Sprint 0 coverage gate at 80% minimum.

### Exclusions

- agent orchestration,
- simulation execution,
- omniverse integration,
- OpenClaw runtime logic.

## Planning Assumptions

- sprint length: 2 weeks,
- target environment: local-first single-store deployment,
- architecture stack: FastAPI, PostgreSQL, Redis, Neo4j, Qdrant, Next.js, LangGraph,
- priority: working system over broad polish.

## Sprint 1 (Weeks 1-2): Core Agent Runtime

Status: complete — runtime wired and tested; see `SPRINT_1_CORE_RUNTIME.md`.

### Objective

Stand up the minimum agent runtime so KiranaAI can ingest data, coordinate core agents, and persist decisions locally.

### Scope

- agent base classes,
- Store Manager, Demand Forecast, and Inventory agents,
- shared and private memory foundations,
- agent communication bus,
- FastAPI backend with agent endpoints,
- PostgreSQL core data models,
- local Docker Compose deployment.

### Workstreams

#### 1. Agent runtime
- define `BaseAgent`, task model, and response schema,
- implement Store Manager orchestration loop,
- add Demand Forecast and Inventory agent adapters.

#### 2. Communication bus
- define message envelope,
- implement direct messages and broadcasts,
- persist task lifecycle state.

#### 3. Memory foundation
- private agent memory store,
- shared memory namespaces for inventory and forecast,
- memory gateway service.

#### 4. Data model
- create tables for products, inventory snapshots, forecasts, tasks, decisions, approvals,
- seed demo data for one store.

#### 5. Platform
- Docker Compose for backend, Postgres, Redis, Neo4j, Qdrant, frontend placeholder,
- health checks and boot scripts.

### Deliverables

- running local stack,
- three core agents responding to API requests,
- persisted tasks and decisions,
- inventory-driven replenishment recommendation demo.

### Acceptance Criteria

- FastAPI exposes agent task endpoints,
- Store Manager can request a forecast and inventory assessment,
- decisions are stored in PostgreSQL,
- shared memory updates after new sales events,
- local environment boots in one command.

### Demo Scenario

"Demand spike on milk triggers forecast refresh and replenishment recommendation."

### Risks

- overbuilding the agent framework,
- unclear data contracts between services,
- too much time spent on UI before runtime is stable.

## Sprint 2 (Weeks 3-4): Extended Agents + Frontend

Status: backend complete (debates, knowledge graph, festival demo); frontend
builds on mock data — live API binding pending. See
`SPRINT_2_DEBATES_AND_GRAPH.md`.

### Objective

Add the remaining domain agents, introduce structured debates, and ship an operator-facing Mission Control dashboard.

### Scope

- Procurement, Merchandising, Marketing, Financial, Customer agents,
- debate framework and multi-agent rooms,
- Neo4j knowledge graph integration,
- Next.js frontend scaffolding,
- Mission Control dashboard,
- agent conversation viewer.

### Workstreams

#### 1. Agent expansion
- implement five new agents with prompt contracts,
- register AgentCards and capabilities,
- connect each agent to allowed tools and memory namespaces.

#### 2. Debate framework
- message types for discussions, debates, escalations,
- debate phase state machine,
- consensus output from Store Manager.

#### 3. Knowledge graph
- create Neo4j node and edge schema,
- load suppliers, products, promotions, decisions,
- expose graph query APIs.

#### 4. Frontend
- scaffold Next.js app,
- build Mission Control dashboard,
- build task/debate timeline viewer,
- build approval inbox skeleton.

### Deliverables

- all eight agents registered and callable,
- debate session API and persistence,
- graph-backed relationship queries,
- working frontend showing agent activity and decisions.

### Acceptance Criteria

- a multi-agent scenario uses at least four agents in one flow,
- debate transcripts are visible in UI,
- operators can inspect decision evidence,
- knowledge graph queries inform at least one agent recommendation.

### Demo Scenario

"Festival week planning combines forecast, inventory, procurement, finance, and marketing into one approved trade plan."

### Risks

- agent sprawl without enough guardrails,
- frontend drift from backend contracts,
- graph modeling taking too long for the sprint.

## Sprint 3 (Weeks 5-6): Evaluation + Learning

### Objective

Close the loop by adding evaluation, self-reflection, approvals, observability, and vector memory retrieval.

### Scope

- 5-level evaluation framework,
- agent learning loop,
- human-in-the-loop approval flows,
- observability dashboards,
- Qdrant vector memory integration,
- end-to-end demo scenario.

### Workstreams

#### 1. Evaluation
- implement scoring jobs for levels 1-5,
- add evaluation tables and APIs,
- compute overall agent trust scores.

#### 2. Learning loop
- generate agent reflections after major decisions,
- write private memory updates,
- retrieve historical decisions through vector search.

#### 3. Human approval
- complete approval queue UX,
- approval comments, edit flow, reject flow,
- policy thresholds by decision type.

#### 4. Observability
- add traces, logs, and metrics with `context_id`,
- create operator dashboards for latency, failures, and approval backlog.

### Deliverables

- evaluation dashboard,
- reflection-to-memory pipeline,
- approval workflow in UI,
- Qdrant-backed retrieval for past cases,
- polished demo covering trigger -> debate -> approval -> learning.

### Acceptance Criteria

- every major decision receives a score,
- agents can retrieve prior similar decisions,
- approval flows are fully traceable,
- demo completes without manual database intervention.

### Demo Scenario

"Milk demand spike produces a debated procurement plan, human approval, execution, evaluation, and memory update."

## Cross-Sprint Backlog Themes

- security and RBAC,
- seed data quality,
- local-to-cloud deployment parity,
- prompt and tool versioning,
- tenant/store isolation.

## Definition of Done per Sprint

A sprint is done when:

- committed scope works end-to-end,
- acceptance criteria pass,
- architecture docs are updated,
- demo scenario runs reliably,
- blockers for the next sprint are documented and minimized.
