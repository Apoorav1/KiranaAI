# KiranaAI Scaling Roadmap

KiranaAI should scale in deliberate phases: first prove single-store value, then add multi-store orchestration, then generalize across verticals, and finally evolve into a marketplace platform.

## 1. Phase Summary

| Phase | Scope | Primary goal |
| --- | --- | --- |
| Phase 1 | Single store | prove operational and economic value |
| Phase 2 | Multi-store (10-50 stores) | standardize and replicate |
| Phase 3 | Multi-vertical | generalize agent system across business models |
| Phase 4 | Marketplace | open network of stores, suppliers, and services |

## 2. Phase 1: Single Store

### Product goal

Show that KiranaAI can help one neighborhood store make better decisions daily.

### Technical shape

- single tenant,
- local-first Docker deployment,
- one PostgreSQL instance,
- one Neo4j instance,
- one Qdrant instance,
- simple approval workflow.

### Architecture priorities

- reliable event ingestion,
- clean agent contracts,
- shared memory stability,
- strong audit trail,
- visible operator dashboard.

### Success criteria

- daily usage by an operator,
- measurable reduction in stockouts,
- at least one repeated agent-driven workflow,
- trusted approval process.

### Technical considerations

- optimize for simplicity over scale,
- keep schemas tenant-ready even if only one tenant exists,
- ensure all entities include `store_id` and `tenant_id`,
- store all message and decision IDs for later replay.

## 3. Phase 2: Multi-Store (10-50 Stores)

### Product goal

Operate multiple stores with shared learnings but controlled local autonomy.

### Architecture evolution

- central control plane for APIs and agent orchestration,
- store-aware routing and policy packs,
- PostgreSQL partitioning by tenant/store,
- Redis streams or queueing for asynchronous jobs,
- read replicas for dashboards,
- managed Neo4j and Qdrant clusters.

### New capabilities

- compare stores and transfer best practices,
- regional demand views,
- store benchmarking,
- approval routing by manager hierarchy,
- per-store model and policy tuning.

### Technical considerations

- enforce tenancy in every service,
- isolate secrets per store connector,
- use background workers for heavy planning,
- add observability by tenant/store,
- introduce rate limiting and back-pressure.

### Risks

- cross-tenant data leakage,
- inconsistent policies across stores,
- dashboard queries overloading primary OLTP storage.

## 4. Phase 3: Multi-Vertical (Grocery, Pharmacy, Restaurant)

### Product goal

Generalize KiranaAI from neighborhood grocery into adjacent retail and commerce verticals.

### Architecture evolution

- vertical-specific ontology packs,
- configurable agent skill profiles,
- pluggable policy rules by vertical,
- additional entity types in graph and memory,
- workflow templates tuned per vertical.

### Examples

- grocery: spoilage, daily replenishment,
- pharmacy: compliance, substitutions, expiry sensitivity,
- restaurant: recipe BOMs, prep planning, perishables.

### Technical considerations

- separate core runtime from vertical modules,
- allow per-vertical prompts, metrics, and approval thresholds,
- version graph schemas and memory collections,
- preserve common message protocol and evaluation model.

### Success criteria

- one shared runtime supporting at least three verticals,
- vertical-specific dashboards and KPIs,
- no major rewrite required when adding a new vertical.

## 5. Phase 4: Marketplace

### Product goal

Turn KiranaAI into a network platform that connects stores, suppliers, service providers, and potentially financial products.

### Architecture evolution

- external API gateway,
- partner onboarding flows,
- supplier and catalog APIs,
- multi-party permissions and contracts,
- billing and usage metering,
- data products and analytics layer.

### Marketplace features

- supplier discovery and recommendations,
- pooled buying opportunities,
- promotional network campaigns,
- embedded financing signals,
- third-party agent or tool integrations.

### Technical considerations

- strong API auth and partner isolation,
- marketplace-grade audit logging,
- pricing and billing events,
- SLA-aware queueing and workload isolation,
- legal and compliance controls for shared data.

## 6. Cross-Phase Technical Themes

### 6.1 Data architecture

- OLTP in PostgreSQL,
- graph reasoning in Neo4j,
- vector retrieval in Qdrant or Chroma,
- analytics warehouse added when cross-store reporting grows.

### 6.2 Runtime architecture

- stateless FastAPI app tier,
- LangGraph workers for orchestration,
- event-driven bus for multi-agent collaboration,
- human approval services separated as platform capability.

### 6.3 Security and governance

- OIDC for humans,
- service identity for agents,
- row-level or tenant-isolated data access,
- immutable decisions and approvals,
- prompt and model version tracking.

### 6.4 Reliability

- retries with idempotency keys,
- circuit breakers for external suppliers,
- outbox/event pattern for decision publication,
- SLOs by workflow class.

## 7. Suggested SLO Maturity by Phase

| Phase | API p95 | Decision latency target | Availability target |
| --- | --- | --- | --- |
| Phase 1 | < 800 ms | < 2 min for major flows | 95% |
| Phase 2 | < 500 ms | < 90 sec | 99% |
| Phase 3 | < 400 ms | < 60 sec | 99.5% |
| Phase 4 | < 300 ms | < 45 sec | 99.9% |

## 8. Investment Priorities Over Time

1. prove decision quality,
2. harden tenancy and observability,
3. modularize for vertical expansion,
4. build partner-facing platform APIs,
5. add monetization and marketplace controls.

## 9. Recommended Trigger to Move Phases

- **Phase 1 -> 2:** repeatable value in one store and demand from nearby stores.
- **Phase 2 -> 3:** common runtime stable and multi-store operations manageable.
- **Phase 3 -> 4:** strong cross-vertical platform primitives and partner demand.
