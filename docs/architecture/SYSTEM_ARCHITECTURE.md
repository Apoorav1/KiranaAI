# KiranaAI System Architecture

KiranaAI is an AI-native operating system for neighborhood commerce. It combines a multi-agent control plane, shared memory, operational data systems, and human approval workflows to help a store plan, decide, and act with traceability.

## 1. Architecture Principles

- **Local-first by default:** run for one store on a laptop or edge mini-PC.
- **Multi-agent, not monolithic:** specialized agents own bounded decisions.
- **Human-governed autonomy:** high-impact actions require operator approval.
- **Memory-centric reasoning:** every decision can use operational, shared, and long-term memory.
- **Auditability first:** each recommendation, debate, and approval is persisted.
- **Scale by composition:** the same stack expands from one store to many stores.

## 2. System Overview

```mermaid
flowchart TD
    UI[Front-End Visualization Layer\nNext.js Mission Control] --> APIGW[FastAPI Backend / API Gateway]
    APIGW --> OCL[OpenClaw Agent Layer\n8 domain agents + Store Manager]
    OCL --> BUS[Agent Communication Bus\nA2A-inspired message fabric]
    BUS --> MEM[Shared Memory Layer\nstate + working context]
    MEM --> LTM[Long-Term Knowledge Layer\nvector store + knowledge graph]
    BUS --> DEC[Decision Engine\nLangGraph workflows + policy rules]
    DEC --> HITL[Human Approval Layer\noperator review + override]
    DEC --> ODS[Operational Data Layer\nPostgreSQL + Redis + external connectors]
    ODS --> UI
    LTM --> OCL
    MEM --> OCL
    HITL --> OCL
```

## 3. The Eight Architectural Layers

| Layer | Core responsibility | Main components | Output to next layer |
| --- | --- | --- | --- |
| **1. OpenClaw Agent Layer** | Execute domain reasoning and produce recommendations | Store Manager, Demand Forecast, Inventory, Procurement, Merchandising, Marketing, Financial, Customer agents | Structured intents, plans, and messages |
| **2. Agent Communication Bus** | Route tasks, debates, broadcasts, and escalations | A2A-inspired message router, task registry, event stream, discussion rooms | Ordered conversations and task state changes |
| **3. Shared Memory Layer** | Maintain current cross-agent working state | Redis cache, shared state service, state snapshots, feature flags | Latest context for decision making |
| **4. Long-Term Knowledge Layer** | Persist patterns, historical decisions, and semantic memory | Qdrant or Chroma, Neo4j, document embeddings, retrieval service | Retrieved evidence and analogs |
| **5. Decision Engine** | Orchestrate agent workflows and policy checks | LangGraph graphs, policy rules, scoring functions, simulation hooks | Candidate decisions, approvals needed, execution plan |
| **6. Human Approval Layer** | Allow operator review and override | Approval inbox, confidence thresholds, audit trail, notifications | Approved, rejected, or edited actions |
| **7. Operational Data Layer** | Store transactional business data and integrations | PostgreSQL, Redis, ETL jobs, POS/ERP adapters, vendor feeds | Ground-truth data and action execution results |
| **8. Front-End Visualization Layer** | Surface system status and decisions | Next.js dashboard, charts, task timeline, debate viewer | Human understanding and control |

## 4. Layer-by-Layer Design

### 4.1 OpenClaw Agent Layer

This is the decision surface of KiranaAI. Agents are domain-specialized and coordinated by the **Store Manager Agent (COO)**. Agents do not directly mutate core systems; they propose actions through the Decision Engine and bus.

Typical agent outputs:

- `forecast.update`
- `inventory.replenishment_plan`
- `procurement.vendor_recommendation`
- `approval.request`
- `marketing.campaign_brief`

### 4.2 Agent Communication Bus

The bus provides:

- direct messages for delegated work,
- broadcast messages for store-wide signals,
- discussion rooms for collaborative planning,
- debate sessions for disagreement resolution,
- escalation sessions for human review.

The bus persists every message with `context_id`, `task_id`, `priority`, and `trace_id` so a decision can be replayed.

### 4.3 Shared Memory Layer

Shared memory is the live state all agents can read through controlled interfaces. It includes:

- current inventory snapshot,
- active promotions,
- latest demand forecasts,
- supplier SLA status,
- pending approvals,
- store operating mode.

This layer is optimized for fast reads, short retention, and versioned state.

### 4.4 Long-Term Knowledge Layer

Long-term knowledge stores reusable experience:

- successful promotions for similar neighborhoods,
- monsoon and festival demand patterns,
- customer segment preferences,
- vendor reliability history,
- past debates and their outcomes.

Two storage modes are used:

- **Vector memory (Qdrant or Chroma)** for semantic retrieval.
- **Knowledge graph (Neo4j)** for connected reasoning across customers, products, suppliers, and events.

### 4.5 Decision Engine

The Decision Engine is the orchestrator. It converts agent messages into governed workflows using **LangGraph**.

Example graph stages:

1. detect trigger,
2. gather evidence,
3. request specialist opinions,
4. run policy checks,
5. compute confidence and risk,
6. decide approval path,
7. publish execution artifact.

### 4.6 Human Approval Layer

Human approval is required when:

- spend exceeds configured thresholds,
- margins fall below guardrails,
- customer-facing actions affect many users,
- agents remain in unresolved debate,
- policy violations are detected.

Approval outcomes are persisted as first-class decision events.

### 4.7 Operational Data Layer

This is the system-of-record layer.

**Primary stores**

- **PostgreSQL:** products, inventory, orders, suppliers, promotions, decisions, approvals.
- **Redis:** cache, session state, bus coordination, lightweight locks.
- **External feeds:** POS, ERP, distributor APIs, catalog imports.

### 4.8 Front-End Visualization Layer

The Next.js frontend provides:

- Mission Control dashboard,
- conversation and debate viewer,
- approval inbox,
- KPI scorecards,
- memory trace explorer,
- store and multi-store switcher.

## 5. Data Flow Between Layers

```mermaid
sequenceDiagram
    participant POS as POS / External Feed
    participant DB as Operational Data Layer
    participant SM as Shared Memory
    participant DE as Decision Engine
    participant AG as Agents
    participant KG as Long-Term Knowledge
    participant HA as Human Approval
    participant UI as Frontend

    POS->>DB: Inventory sale + order + vendor events
    DB->>SM: Update current state snapshot
    DE->>SM: Fetch live context
    DE->>KG: Retrieve analogs, vectors, graph evidence
    DE->>AG: Request specialist assessments
    AG->>DE: Structured recommendations + confidence
    DE->>HA: Submit approval if thresholds triggered
    HA-->>DE: Approve / reject / edit
    DE->>DB: Persist decision and execution artifact
    DB->>UI: Updated KPIs, tasks, and audit trail
```

### 5.1 Canonical Decision Flow

1. A trigger arrives from operations, an agent, or a human.
2. Operational data is normalized into PostgreSQL.
3. Shared memory is refreshed with the latest store state.
4. LangGraph launches a decision workflow.
5. Relevant agents collaborate using the communication bus.
6. Long-term memory retrieval enriches the context.
7. The Decision Engine computes a ranked recommendation.
8. Human approval is requested when rules require it.
9. Approved actions are written back to operational systems.
10. Outcome and evaluation signals are stored for learning.

## 6. Technology Mapping

| Capability | Chosen technology | Why it fits KiranaAI |
| --- | --- | --- |
| API backend and orchestration services | **FastAPI** | Async, typed, easy agent and event endpoints |
| Frontend and mission control | **Next.js** | Strong dashboard UX, server actions, fast iteration |
| Transactional store | **PostgreSQL** | Reliable relational model for products, orders, approvals |
| Graph memory | **Neo4j** | Rich traversal across customers, suppliers, and decisions |
| Vector memory | **Qdrant** or **Chroma** | Semantic recall for cases, patterns, and debates |
| Multi-agent workflow engine | **LangGraph** | Stateful graph execution and branching approval flows |
| Low-latency coordination | **Redis** | Cache, locks, ephemeral bus state, rate limits |
| Containerized local deployment | **Docker Compose** | Easy local-first runtime and reproducibility |

## 7. Core Service Boundaries

### 7.1 FastAPI service domains

```python
from fastapi import APIRouter

router = APIRouter(prefix="/api/v1")

@router.post("/events/ingest")
async def ingest_event(event: dict):
    ...

@router.post("/agents/{agent_id}/tasks")
async def start_agent_task(agent_id: str, payload: dict):
    ...

@router.post("/decisions/{decision_id}/approve")
async def approve_decision(decision_id: str, body: dict):
    ...
```

### 7.2 Frontend modules

- `/mission-control`
- `/agents`
- `/decisions`
- `/memory`
- `/stores/[storeId]`

## 8. Deployment Architecture

### 8.1 Local-first single-store deployment

```mermaid
flowchart LR
    subgraph EdgeNode[Single Store / Founder Laptop / Edge Mini-PC]
        FE[Next.js]
        BE[FastAPI]
        PG[(PostgreSQL)]
        N4[(Neo4j)]
        VD[(Qdrant)]
        RD[(Redis)]
    end
    FE --> BE
    BE --> PG
    BE --> N4
    BE --> VD
    BE --> RD
```

Characteristics:

- all services run via Docker Compose,
- one logical tenant,
- low operational overhead,
- suitable for pilots, demos, and early production.

### 8.2 Scale to multi-store

```mermaid
flowchart TD
    subgraph Region[Regional Control Plane]
        LB[Ingress / API Gateway]
        APP[FastAPI Agent Runtime]
        GRAPH[LangGraph Workers]
        REDIS[(Redis Cluster)]
        QDRANT[(Qdrant Cluster)]
        NEO[(Neo4j Aura / Cluster)]
        PG[(PostgreSQL + read replicas)]
    end
    subgraph Stores[Store Tenants]
        S1[Store 001]
        S2[Store 002]
        S3[Store N]
    end
    Stores --> LB
    APP --> PG
    APP --> REDIS
    APP --> QDRANT
    APP --> NEO
    APP --> GRAPH
```

Scaling choices:

- tenant key on every entity (`tenant_id`, `store_id`),
- per-store policy packs and approval thresholds,
- queue-backed async jobs for heavy planning,
- read replicas for dashboards and analytics,
- optional edge collectors that sync to central control plane.

## 9. Security Model

### 9.1 Identity and authentication

- Human users authenticate through OIDC/OAuth2.
- Service-to-service traffic uses mTLS or signed service tokens.
- Agents authenticate through internal service identity, not shared secrets in prompts.

### 9.2 Authorization

- RBAC for human roles: Founder, Store Manager, Buyer, Finance Lead, Operator.
- ABAC for agent permissions: an agent may only access approved memory namespaces and tool scopes.
- Row-level security in PostgreSQL for tenant isolation.

### 9.3 Data protection

- TLS in transit for all APIs.
- AES-256 at rest for PostgreSQL, Neo4j, and vector store volumes.
- PII minimization for customer data before embedding.
- Prompt redaction before external model calls.

### 9.4 Decision governance

- all high-risk actions require approval,
- policy engine blocks disallowed actions,
- immutable audit entries store prompt summary, evidence, agent participants, and final action.

### 9.5 Operational controls

- secret management via environment injection or vault,
- rate limits on external APIs and agent loops,
- circuit breakers for supplier or POS outages,
- full observability with traces, logs, and decision IDs.

## 10. Reference Data Model

```sql
create table decisions (
    id uuid primary key,
    tenant_id uuid not null,
    store_id uuid not null,
    decision_type text not null,
    status text not null,
    confidence numeric(5,2),
    requires_approval boolean default false,
    created_by_agent text not null,
    approved_by text,
    evidence jsonb not null,
    created_at timestamptz not null default now()
);
```

## 11. Recommended Build Order

1. Stand up FastAPI + PostgreSQL + Redis.
2. Implement the Agent Communication Bus and task registry.
3. Add Store Manager, Demand Forecast, and Inventory agents.
4. Introduce LangGraph decision workflows.
5. Add Neo4j and vector retrieval.
6. Build approval inbox and Mission Control frontend.
7. Add multi-store tenancy and evaluation loops.

## 12. Definition of a Production-Ready Architecture

KiranaAI is production-ready when it can:

- ingest store events reliably,
- run multi-agent planning with traceable evidence,
- require human approval for risky actions,
- persist decisions and outcomes,
- retrieve historical memory for better future decisions,
- isolate stores securely while supporting multi-store analytics.
