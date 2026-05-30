# KiranaAI Memory Architecture

KiranaAI uses three complementary memory layers so agents can act on live facts, collaborate through shared context, and learn from history.

## 1. Memory Principles

- isolate private reasoning history per agent,
- share only what other agents need,
- store reusable knowledge in durable retrievable form,
- version every important state snapshot,
- make memory access policy-driven and auditable.

## 2. Three-Layer Memory Model

```mermaid
flowchart TD
    AG[Agents] --> AM[Agent Memory\nprivate]
    AG --> SM[Shared Memory\nlive cross-agent state]
    AG --> LM[Long-Term Memory\nvector + graph]
    ODS[Operational Data] --> SM
    Decisions[Decisions + Outcomes] --> LM
    Debates[Debates + Approvals] --> LM
```

## 3. Agent Memory (Private)

Each agent owns a private store for introspection and local learning.

**Examples**
- past decisions the agent made,
- recurring error patterns,
- performance by category or store,
- prompt variants and what worked,
- preferred heuristics under specific conditions.

**Characteristics**
- isolated by `agent_id`,
- not directly readable by peer agents,
- writable after reflection and evaluation,
- compact and high-signal.

### 3.1 Suggested schema

```json
{
  "agent_id": "inventory-agent",
  "memory_id": "amem_001",
  "memory_type": "learning_note",
  "summary": "For milk and curd, weekend festival demand spikes are usually under-forecast if weather is ignored.",
  "context_tags": ["dairy", "festival", "weekend"],
  "source_decision_id": "dec_8841",
  "outcome_score": 4.2,
  "created_at": "2026-01-14T19:22:00Z"
}
```

## 4. Shared Memory

Shared memory is the current working state all agents can access through typed interfaces.

**Contents**
- inventory state,
- latest demand forecasts,
- active promotions,
- vendor performance rollups,
- pending approvals,
- store state and operating mode.

**Implementation options**
- Redis for low-latency state,
- PostgreSQL materialized views for durable snapshots,
- event listeners to keep shared memory synced.

### 4.1 Shared memory namespaces

| Namespace | Example keys | Read access | Write access |
| --- | --- | --- | --- |
| `inventory.current` | `sku`, `on_hand`, `days_cover` | all agents | inventory service |
| `forecast.latest` | `sku`, `date`, `forecast_qty` | all agents | forecast service |
| `promotion.active` | `campaign_id`, `discount`, `start_at` | all agents | marketing service |
| `supplier.scorecard` | `supplier_id`, `fill_rate`, `lead_time` | all agents | procurement service |
| `store.state` | `open_status`, `footfall_mode`, `weather_signal` | all agents | operations ingest |
| `approval.queue` | `decision_id`, `status`, `owner` | Store Manager + UI | approval service |

### 4.2 Shared memory API

```python
class SharedMemoryService:
    async def get(self, namespace: str, key: str) -> dict: ...
    async def put(self, namespace: str, key: str, value: dict, version: str) -> None: ...
    async def query(self, namespace: str, filters: dict) -> list[dict]: ...
```

## 5. Long-Term Memory

Long-term memory stores reusable experience and evidence across time.

**Examples**
- successful promotions by locality,
- seasonal demand patterns,
- customer preference shifts,
- supplier reliability history,
- historical debates and approval outcomes.

### 5.1 Storage pattern

- **Vector store (Qdrant or Chroma):** semantic retrieval of cases, notes, and decisions.
- **Knowledge graph (Neo4j):** connected entities and explicit relationships.
- **Document store:** raw artifacts, reports, and transcripts.

### 5.2 Vector memory collections

| Collection | Embedded content | Key metadata |
| --- | --- | --- |
| `decisions` | decision summaries and evidence | `decision_id`, `store_id`, `agent_ids`, `outcome_score` |
| `promotions` | campaign briefs and results | `campaign_id`, `segment`, `uplift_pct` |
| `supplier_history` | vendor incidents, performance notes | `supplier_id`, `category`, `risk_level` |
| `customer_insights` | segment narratives and sentiment summaries | `segment_id`, `locality`, `trust_score` |
| `debates` | proposal/challenge/consensus transcripts | `debate_id`, `participants`, `winner` |

### 5.3 Example vector API

```python
class LongTermMemoryService:
    async def upsert_vector(self, collection: str, id: str, text: str, metadata: dict): ...
    async def search(self, collection: str, query: str, filters: dict | None = None, limit: int = 5): ...
```

## 6. Memory Access Patterns

## 6.1 Read pattern

1. agent receives a task,
2. fetches shared live state,
3. queries long-term memory for analogs,
4. optionally consults private memory for self-reflection hints,
5. produces recommendation with evidence links.

## 6.2 Write pattern

1. decision is made,
2. outcome is evaluated,
3. concise reflection is created,
4. private memory is updated for the agent,
5. shared memory is updated if current state changed,
6. long-term memory stores durable lessons and artifacts.

## 6.3 Memory gateway rules

- agents access memory through services, not direct DB credentials,
- writes are schema-validated,
- every write includes `actor_id`, `source_task_id`, and `tenant_id`,
- customer PII is excluded from embeddings unless explicitly allowed.

## 7. Knowledge Graph Design (Neo4j)

Neo4j is used for explicit reasoning over connected commerce entities.

```mermaid
erDiagram
    Customers ||--o{ Orders : places
    Orders }o--|| Products : contains
    Suppliers ||--o{ Products : supplies
    Promotions }o--o{ Products : features
    Events ||--o{ Orders : influences
    Decisions }o--o{ Products : affects
    Agents ||--o{ Decisions : proposes
```

## 8. Node Schemas

## 8.1 `Customer`

| Property | Type | Description |
| --- | --- | --- |
| `customer_id` | string | unique customer key |
| `name` | string | optional human-readable name |
| `segment` | string | loyalty/value segment |
| `locality` | string | neighborhood cluster |
| `avg_basket_value` | float | average order value |
| `churn_risk` | float | 0-1 risk score |
| `preferences` | list[string] | preferred categories or brands |

## 8.2 `Product`

| Property | Type | Description |
| --- | --- | --- |
| `product_id` | string | SKU or catalog key |
| `name` | string | product name |
| `category` | string | department/category |
| `brand` | string | brand |
| `unit_cost` | float | purchase cost |
| `selling_price` | float | current selling price |
| `shelf_life_days` | int | spoilage sensitivity |

## 8.3 `Supplier`

| Property | Type | Description |
| --- | --- | --- |
| `supplier_id` | string | unique supplier key |
| `name` | string | supplier name |
| `category_focus` | string | product category specialization |
| `lead_time_days` | float | normal lead time |
| `fill_rate` | float | historic fulfillment |
| `payment_terms` | string | credit terms |
| `risk_score` | float | operational/commercial risk |

## 8.4 `Order`

| Property | Type | Description |
| --- | --- | --- |
| `order_id` | string | unique order key |
| `order_type` | string | sale or purchase |
| `store_id` | string | store |
| `order_ts` | datetime | order time |
| `amount` | float | total amount |
| `status` | string | order state |

## 8.5 `Promotion`

| Property | Type | Description |
| --- | --- | --- |
| `promotion_id` | string | unique campaign key |
| `name` | string | campaign name |
| `channel` | string | SMS, WhatsApp, in-store |
| `discount_type` | string | percentage, fixed, bundle |
| `start_at` | datetime | start time |
| `end_at` | datetime | end time |
| `uplift_pct` | float | realized uplift |

## 8.6 `Event`

| Property | Type | Description |
| --- | --- | --- |
| `event_id` | string | unique event key |
| `event_type` | string | festival, weather, supply disruption |
| `locality` | string | impacted geography |
| `start_at` | datetime | start time |
| `end_at` | datetime | end time |
| `severity` | string | low, medium, high |

## 8.7 `Decision`

| Property | Type | Description |
| --- | --- | --- |
| `decision_id` | string | unique decision key |
| `decision_type` | string | pricing, replenishment, promotion |
| `status` | string | proposed, approved, rejected, executed |
| `confidence` | float | 0-1 |
| `requires_approval` | bool | approval flag |
| `outcome_score` | float | post-outcome score |
| `created_at` | datetime | created time |

## 8.8 `Agent`

| Property | Type | Description |
| --- | --- | --- |
| `agent_id` | string | runtime identifier |
| `role` | string | business role |
| `version` | string | prompt/runtime version |
| `owner_domain` | string | inventory, finance, etc. |
| `trust_score` | float | evaluation score |

## 9. Relationship Schemas

| Relationship | From -> To | Key properties |
| --- | --- | --- |
| `PLACES` | `Customer -> Order` | `channel`, `payment_mode` |
| `CONTAINS` | `Order -> Product` | `quantity`, `unit_price` |
| `SUPPLIES` | `Supplier -> Product` | `contract_price`, `moq`, `lead_time_days` |
| `FEATURES` | `Promotion -> Product` | `display_type`, `discount_value` |
| `INFLUENCES` | `Event -> Order` | `impact_score`, `reason` |
| `AFFECTS` | `Decision -> Product` | `expected_uplift`, `risk_level` |
| `PROPOSED_BY` | `Decision -> Agent` | `confidence`, `timestamp` |
| `APPROVED_BY` | `Decision -> Agent/Human` | `timestamp`, `notes` |
| `PREFERS` | `Customer -> Product` | `affinity_score`, `last_seen` |
| `RECOMMENDS` | `Agent -> Decision` | `rank`, `evidence_count` |

## 10. Example Neo4j patterns

```cypher
MATCH (s:Supplier)-[r:SUPPLIES]->(p:Product {category: 'Dairy'})
WHERE r.lead_time_days <= 1 AND s.risk_score < 0.4
RETURN s.name, r.contract_price, s.fill_rate
ORDER BY s.fill_rate DESC, r.contract_price ASC;
```

```cypher
MATCH (e:Event {event_type: 'Festival'})-[i:INFLUENCES]->(o:Order)-[:CONTAINS]->(p:Product)
RETURN p.category, avg(i.impact_score) AS avg_impact
ORDER BY avg_impact DESC;
```

## 11. Memory Governance

- retention policy per namespace,
- vector embedding version tracked in metadata,
- PII tokenization before long-term storage,
- human-approved decisions marked as high-trust exemplars,
- delete or tombstone stale shared memory versions.

## 12. Recommended Implementation Order

1. shared memory service,
2. private memory per agent,
3. decision and debate vectorization,
4. Neo4j graph schema,
5. retrieval fusion between graph and vector memory,
6. memory quality dashboards.
