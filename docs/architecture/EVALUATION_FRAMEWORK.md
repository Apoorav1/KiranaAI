# KiranaAI Evaluation Framework

KiranaAI evaluates agents on business results, reasoning quality, collaboration, human trust, and self-improvement. The framework is designed to support both launch readiness and continuous learning.

## 1. Evaluation Philosophy

- measure outcomes, not just activity,
- separate good reasoning from lucky outcomes,
- reward healthy collaboration,
- keep humans in the scoring loop,
- convert evaluations into memory updates and better future behavior.

## 2. Five-Level Evaluation Model

```mermaid
flowchart LR
    L1[Level 1\nOutcome] --> L2[Level 2\nReasoning]
    L2 --> L3[Level 3\nCollaboration]
    L3 --> L4[Level 4\nHuman Feedback]
    L4 --> L5[Level 5\nSelf-Reflection]
    L5 --> Improve[Memory Update + Improvement]
```

## 3. Level 1: Outcome Evaluation

Measures real business impact per agent.

| Agent | Primary outcome metrics |
| --- | --- |
| Store Manager | plan execution success, store-level gross margin, decision latency |
| Demand Forecast | MAPE, bias, confidence interval calibration |
| Inventory | stockout rate, spoilage, days of inventory |
| Procurement | purchase cost savings, on-time fill rate, sourcing resilience |
| Merchandising | sell-through uplift, category conversion, assortment win rate |
| Marketing | campaign ROI, redemption rate, repeat purchase uplift |
| Financial | cash forecast accuracy, margin protection, working capital turns |
| Customer | churn risk precision, sentiment improvement, trust-risk recall |

### 3.1 Outcome scoring rubric

| Score | Meaning |
| --- | --- |
| 5 | materially exceeded target |
| 4 | met target with minor variance |
| 3 | acceptable but inconsistent |
| 2 | materially below target |
| 1 | harmful or repeatedly wrong |

## 4. Level 2: Reasoning Evaluation

Tests whether the agent reached a conclusion in a sound way.

### 4.1 Dimensions

- decision quality,
- logical consistency,
- hallucination rate,
- evidence quality,
- uncertainty calibration,
- policy adherence.

### 4.2 Reasoning rubric

| Dimension | 5 | 3 | 1 |
| --- | --- | --- | --- |
| Decision quality | clear trade-offs, optimal action | plausible action, incomplete trade-offs | weak or unsafe action |
| Logical consistency | no contradictions | minor gaps | self-contradictory |
| Hallucination rate | none observed | some unsupported claims | repeated fabricated facts |
| Evidence quality | multi-source, relevant, recent | partial support | little or no evidence |
| Uncertainty handling | calibrated and explicit | partially stated | hidden or misleading |

### 4.3 Example reasoning evaluator output

```json
{
  "decision_id": "dec_8841",
  "agent_id": "procurement-agent",
  "reasoning_score": 4.4,
  "hallucination_rate": 0.0,
  "evidence_quality": 4.7,
  "notes": ["Strong vendor comparison", "Cash downside scenario missing"]
}
```

## 5. Level 3: Collaboration Evaluation

This level measures how well agents work together.

### 5.1 Metrics

- communication quality,
- handoff completeness,
- conflict resolution quality,
- debate participation quality,
- duplicate work rate,
- consensus efficiency.

### 5.2 Collaboration rubric

| Score | Meaning |
| --- | --- |
| 5 | concise, evidence-rich, resolves conflict productively |
| 4 | clear collaboration with minor rework |
| 3 | acceptable but noisy or repetitive |
| 2 | frequent misalignment or weak handoffs |
| 1 | harmful conflict, confusion, or task thrashing |

## 6. Level 4: Human Feedback

Human operators score whether agents are practically useful.

### 6.1 Human feedback dimensions

- usefulness,
- trust,
- accuracy,
- actionability,
- effort saved,
- override necessity.

### 6.2 Rating scale

Use a 1-5 scale after meaningful decisions.

| Rating | Interpretation |
| --- | --- |
| 5 | immediately useful, trustworthy, and actionable |
| 4 | useful with light edits |
| 3 | mixed value |
| 2 | required substantial correction |
| 1 | not usable |

### 6.3 Feedback payload

```json
{
  "decision_id": "dec_8841",
  "reviewer_id": "human_store_manager_01",
  "usefulness": 4,
  "trust": 4,
  "accuracy": 5,
  "actionability": 4,
  "comments": "Good recommendation; I reduced the order size due to same-day cash needs."
}
```

## 7. Level 5: Self-Reflection

After major decisions, agents produce a short retrospective.

### 7.1 Reflection questions

- what assumption mattered most?
- what evidence was strongest or weakest?
- what would I do differently next time?
- what memory should be updated?
- was my confidence appropriately calibrated?

### 7.2 Reflection template

```text
Decision: {decision_id}
What happened: {summary}
What went well: {wins}
What I missed: {gaps}
Confidence review: {calibration}
Memory update: {proposed_memory_entry}
```

## 8. Agent Learning Loop

```mermaid
flowchart LR
    D[Decision] --> O[Outcome]
    O --> E[Evaluation]
    E --> R[Reflection]
    R --> M[Memory Update]
    M --> I[Improvement]
    I --> D
```

### 8.1 Operational loop

1. decision is logged,
2. actual outcome arrives,
3. evaluation services score the event,
4. agent reflects on the result,
5. memory is updated,
6. prompt or policy tuning is proposed,
7. future runs use better priors.

## 9. Composite Scoring Model

A practical weighted score for each agent:

```text
overall_score =
  0.35 * outcome_score +
  0.25 * reasoning_score +
  0.15 * collaboration_score +
  0.15 * human_feedback_score +
  0.10 * self_reflection_score
```

## 10. Thresholds and Gating

| Overall score | Meaning | Runtime consequence |
| --- | --- | --- |
| `>= 4.5` | trusted | low-friction approvals for allowed actions |
| `4.0 - 4.49` | strong | standard production mode |
| `3.5 - 3.99` | watch | increased review sampling |
| `3.0 - 3.49` | risky | mandatory approval for more actions |
| `< 3.0` | unsafe | restricted autonomy, prompt and tool review |

### 10.1 Hard-stop conditions

- hallucination rate above policy threshold,
- repeated human rejection for the same decision type,
- margin or cash guardrail breach caused by the agent,
- privacy or policy violation.

## 11. Dashboard Requirements

The evaluation dashboard should support:

- overall score by agent and by store,
- drilldown by level 1-5,
- trend over time,
- top failure modes,
- hallucination incidents,
- debate quality and approval latency,
- human override rate,
- memory updates generated from reflection.

### 11.1 Minimum widgets

| Widget | Purpose |
| --- | --- |
| Agent scorecards | quick health by agent |
| Decision funnel | created -> approved -> executed -> evaluated |
| Hallucination tracker | unsupported claims and severity |
| Human trust trend | trust score over time |
| Collaboration heatmap | which agents work well together |
| Reflection backlog | pending memory updates |

## 12. Data Model Suggestions

```sql
create table agent_evaluations (
    id uuid primary key,
    decision_id uuid not null,
    agent_id text not null,
    outcome_score numeric(4,2),
    reasoning_score numeric(4,2),
    collaboration_score numeric(4,2),
    human_feedback_score numeric(4,2),
    self_reflection_score numeric(4,2),
    overall_score numeric(4,2),
    created_at timestamptz not null default now()
);
```

## 13. Recommended Rollout

1. start with outcome and human feedback,
2. add reasoning evaluators,
3. measure collaboration quality from bus transcripts,
4. require reflections for high-impact decisions,
5. use scores to tune autonomy thresholds.
