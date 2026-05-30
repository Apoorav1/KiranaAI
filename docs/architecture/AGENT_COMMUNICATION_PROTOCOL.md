# KiranaAI Agent Communication Protocol

KiranaAI uses an internal communication protocol inspired by the Google A2A protocol. The goal is to let agents discover each other, exchange structured work, collaborate in debates, and escalate to humans with traceability.

## 1. Protocol Goals

- typed communication instead of free-form chat,
- explicit task lifecycle and state transitions,
- interoperable agent discovery through AgentCards,
- replayable debates and approvals,
- safe multi-agent execution inside one store or across many stores.

## 2. Transport Model

| Capability | Recommended transport |
| --- | --- |
| Synchronous send | `POST /api/v1/bus/messages` |
| Task polling | `GET /api/v1/tasks/{task_id}` |
| Streaming updates | Server-Sent Events on `/api/v1/tasks/{task_id}/stream` |
| Push notifications | signed webhook callbacks |
| Agent discovery | `GET /.well-known/agent-card.json` or internal registry |

## 3. Core Envelope

All messages share the same envelope.

```json
{
  "message_id": "msg_01JQ3E7R8N3Y",
  "context_id": "ctx_store_001_milk_spike",
  "task_id": "task_replenishment_001",
  "sender": {
    "agent_id": "inventory-agent",
    "role": "agent",
    "tenant_id": "tenant_demo",
    "store_id": "store_001"
  },
  "receiver": {
    "agent_id": "procurement-agent",
    "mode": "direct"
  },
  "type": "DirectMessage",
  "priority": "high",
  "timestamp": "2026-01-14T08:30:00Z",
  "payload": {
    "intent": "request_vendor_options",
    "content": {
      "sku": "MILK_500ML",
      "required_units": 180,
      "lead_time_hours": 12
    }
  },
  "context": {
    "decision_id": "dec_8841",
    "reference_task_ids": ["task_forecast_119"],
    "evidence": ["forecast_snapshot_2026_01_14", "inventory_snapshot_2026_01_14"]
  }
}
```

### 3.1 Required fields

| Field | Description |
| --- | --- |
| `message_id` | globally unique message identifier |
| `context_id` | groups all related tasks and messages |
| `task_id` | unit of work being advanced |
| `sender` | source agent or human |
| `receiver` | destination agent, room, debate, or approval queue |
| `type` | protocol message type |
| `payload` | business content |
| `context` | references, evidence, metadata |
| `priority` | `low`, `normal`, `high`, `critical` |
| `timestamp` | ISO 8601 event time |

## 4. Message Types

## 4.1 DirectMessage

Used for one-to-one delegation or question-answering.

```json
{
  "type": "DirectMessage",
  "receiver": {"agent_id": "financial-agent", "mode": "direct"},
  "payload": {
    "intent": "assess_cash_impact",
    "content": {"po_value": 16250, "payment_terms": "7_days"}
  }
}
```

## 4.2 BroadcastMessage

Used when many agents should observe the same signal.

```json
{
  "type": "BroadcastMessage",
  "receiver": {"agent_group": "all-store-agents", "mode": "broadcast"},
  "payload": {
    "intent": "store_event",
    "content": {"event": "festival_week_start", "expected_footfall_uplift": 0.22}
  }
}
```

## 4.3 DiscussionRoom

A persistent shared thread for collaborative planning.

```json
{
  "type": "DiscussionRoom",
  "receiver": {"room_id": "room_weekly_planning", "mode": "room"},
  "payload": {
    "intent": "weekly_trade_plan",
    "participants": ["store-manager-agent", "inventory-agent", "marketing-agent"]
  }
}
```

## 4.4 DebateSession

A structured room for disagreement resolution.

```json
{
  "type": "DebateSession",
  "receiver": {"debate_id": "debate_milk_spike_01", "mode": "debate"},
  "payload": {
    "intent": "resolve_replenishment_tradeoff",
    "position": "increase_order_by_180_units",
    "requested_reviewers": ["financial-agent", "procurement-agent"]
  }
}
```

## 4.5 EscalationSession

Routes a decision to a human approval queue or operator.

```json
{
  "type": "EscalationSession",
  "receiver": {"human_queue": "store-approvals", "mode": "approval"},
  "payload": {
    "intent": "approve_purchase_order",
    "content": {
      "decision_id": "dec_8841",
      "reason": "spend_threshold_exceeded",
      "recommended_action": "Approve PO for 180 units of milk"
    }
  }
}
```

## 5. Task Lifecycle

KiranaAI uses a simplified store-operations lifecycle:

`Created -> InProgress -> NeedsApproval -> Approved / Rejected -> Completed`

```mermaid
stateDiagram-v2
    [*] --> Created
    Created --> InProgress
    InProgress --> NeedsApproval
    InProgress --> Completed
    NeedsApproval --> Approved
    NeedsApproval --> Rejected
    Approved --> Completed
    Rejected --> Completed
```

### 5.1 State meanings

| State | Meaning |
| --- | --- |
| `Created` | task registered, not yet worked |
| `InProgress` | at least one agent is actively processing it |
| `NeedsApproval` | waiting for human review or policy override |
| `Approved` | approval granted, execution may continue |
| `Rejected` | approval denied or proposal blocked |
| `Completed` | final terminal state with artifact and audit record |

### 5.2 Task record schema

```json
{
  "task_id": "task_replenishment_001",
  "context_id": "ctx_store_001_milk_spike",
  "created_by": "store-manager-agent",
  "owner": "inventory-agent",
  "status": "InProgress",
  "artifacts": [],
  "approval": {
    "required": true,
    "status": "NeedsApproval",
    "approver_role": "store_manager"
  },
  "updated_at": "2026-01-14T08:33:00Z"
}
```

## 6. Agent Discovery with AgentCard

Agents expose an **AgentCard** compatible with A2A-style discovery.

```json
{
  "name": "Inventory Agent",
  "description": "Optimizes replenishment, safety stock, and shelf health for KiranaAI.",
  "version": "1.0.0",
  "provider": {
    "organization": "KiranaAI",
    "url": "https://kiranaai.local"
  },
  "url": "https://kiranaai.local/.well-known/agent-card.json",
  "capabilities": {
    "streaming": true,
    "push_notifications": true,
    "extended_agent_card": true
  },
  "skills": [
    {
      "id": "replenishment-planning",
      "name": "Replenishment Planning",
      "description": "Generates replenishment plans using stock, forecast, and supplier lead times.",
      "inputModes": ["application/json"],
      "outputModes": ["application/json"]
    }
  ],
  "interfaces": [
    {
      "transport": "https",
      "protocol": "kirana-a2a",
      "endpoint": "/api/v1/bus/messages"
    }
  ]
}
```

### 6.1 Discovery modes

- **Well-known URI:** preferred for internal platform services.
- **Curated registry:** required for multi-store and multi-vertical discovery.
- **Static configuration:** acceptable for local development.

## 7. Debate Framework

Debates are structured, time-boxed, and evidence-first.

### 7.1 Debate phases

`Proposal -> Challenge -> Counterargument -> Risk Assessment -> Consensus -> Human Approval`

```mermaid
flowchart LR
    P[Proposal] --> C[Challenge]
    C --> CA[Counterargument]
    CA --> R[Risk Assessment]
    R --> CS[Consensus]
    CS --> HA[Human Approval]
```

### 7.2 Phase rules

| Phase | Owner | Required output |
| --- | --- | --- |
| Proposal | proposing agent | recommendation, evidence, confidence |
| Challenge | reviewer agent | strongest objections, missing evidence |
| Counterargument | proposer | response to objections, revised plan |
| Risk Assessment | Financial or Store Manager | downside scenarios, policy flags |
| Consensus | Store Manager | winning option and rationale |
| Human Approval | operator | approve, reject, edit |

### 7.3 Debate artifact schema

```json
{
  "debate_id": "debate_milk_spike_01",
  "topic": "How much milk should be procured for a forecasted spike?",
  "participants": ["inventory-agent", "procurement-agent", "financial-agent", "store-manager-agent"],
  "phase": "Risk Assessment",
  "positions": [
    {"agent_id": "inventory-agent", "proposal": "order_180_units", "confidence": 0.83},
    {"agent_id": "financial-agent", "proposal": "order_120_units", "confidence": 0.71}
  ],
  "consensus": null
}
```

## 8. Concrete Example: Milk Demand Spike

### 8.1 Scenario

- Forecast Agent detects a 35% spike in milk demand due to a local festival and heatwave.
- Inventory Agent predicts a stockout in 18 hours.
- Procurement Agent has two vendor options.
- Financial Agent warns that the larger order stresses daily cash.
- Store Manager must resolve the trade-off.

### 8.2 Sequence

```mermaid
sequenceDiagram
    participant DF as Demand Forecast
    participant INV as Inventory
    participant PROC as Procurement
    participant FIN as Financial
    participant SM as Store Manager
    participant H as Human

    DF->>INV: DirectMessage demand spike + confidence band
    INV->>PROC: DirectMessage replenishment request for 180 units
    PROC->>FIN: DirectMessage compare vendor/cash options
    FIN-->>SM: DebateSession challenge: lower PO due to cash risk
    PROC-->>SM: DebateSession counterargument: vendor A gives better fill rate
    SM->>SM: Consensus: split PO between vendor A and B
    SM->>H: EscalationSession because PO exceeds threshold
    H-->>SM: Approved with cap of 150 units today + 30 tomorrow
    SM->>INV: BroadcastMessage approved execution plan
```

### 8.3 Example messages

**1. Forecast to Inventory**

```json
{
  "type": "DirectMessage",
  "sender": {"agent_id": "demand-forecast-agent"},
  "receiver": {"agent_id": "inventory-agent"},
  "payload": {
    "intent": "forecast_alert",
    "content": {
      "sku": "MILK_500ML",
      "predicted_demand": 310,
      "baseline_demand": 230,
      "confidence": 0.81,
      "drivers": ["festival", "heatwave", "last-year-pattern"]
    }
  }
}
```

**2. Inventory opens a debate**

```json
{
  "type": "DebateSession",
  "sender": {"agent_id": "inventory-agent"},
  "receiver": {"debate_id": "debate_milk_spike_01"},
  "payload": {
    "intent": "resolve_order_quantity",
    "position": {
      "recommended_units": 180,
      "reasoning": "Projected stockout before noon tomorrow if no action is taken"
    }
  }
}
```

**3. Store Manager escalation**

```json
{
  "type": "EscalationSession",
  "sender": {"agent_id": "store-manager-agent"},
  "receiver": {"human_queue": "store-approvals"},
  "payload": {
    "intent": "approval_request",
    "content": {
      "decision_summary": "Split purchase order: 150 units today, 30 units tomorrow morning",
      "why_now": "Avoid stockout during festival spike while respecting cash cap",
      "financial_risk": "medium",
      "customer_risk_if_rejected": "high"
    }
  }
}
```

## 9. Operational Rules

- Every message must reference a `context_id`.
- Only Store Manager may mark a debate as consensus reached.
- Any `critical` priority message triggers audit logging and alerting.
- Human decisions are immutable append-only events.
- Agents may not silently downgrade task priority.

## 10. Implementation Notes

- store the message envelope in PostgreSQL JSONB for auditability,
- publish state changes to Redis streams for real-time UI updates,
- use LangGraph node IDs as `task_id` when the task is graph-owned,
- attach evidence handles instead of large payloads when possible.
