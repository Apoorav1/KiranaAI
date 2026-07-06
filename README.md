# 🏪 KiranaAI — AI-Native Neighborhood Commerce Operating System

> **KiranaAI is not a traditional SaaS application. It is an AI-Native Operating System for Commerce** — a platform where store owners manage their entire business through a society of specialized AI agents that collaborate, debate, learn, and continuously improve.

---

## 🧠 Core Philosophy

```
Traditional Software:  Human → Workflow → System
AI-Native Software:    Human → Agent Society → Continuous Reasoning → Action
```

The AI agents **are** the operating model. The UI is merely a window into the decisions, reasoning, memory, and actions of the agent society.

---

## 🎯 System Objectives

Help independent retailers:
- 📈 Increase revenue & improve margins
- 📦 Reduce stockouts & waste
- 🔄 Optimize procurement & inventory turns
- 👥 Improve customer retention
- ⚡ Increase operational efficiency

Every agent action is measurable against these outcomes.

---

## 🤖 Agent Society (8 Specialized Agents)

| Agent | Role | Personality | Key Metrics |
|-------|------|-------------|-------------|
| **Store Manager** | COO / Coordinator | Practical, strategic | Profitability, decision quality |
| **Demand Forecast** | Chief Planning Officer | Analytical, data-driven | Forecast MAPE, accuracy |
| **Inventory** | Inventory Planner | Conservative, risk-aware | Stockout rate, inventory turns |
| **Procurement** | Category Buyer | Negotiator, cost optimizer | Purchase savings, supplier perf |
| **Merchandising** | Category Manager | Creative, customer-focused | Basket size, category growth |
| **Marketing** | Growth Leader | Community builder | Retention, campaign ROI |
| **Financial** | CFO | Conservative, ROI-focused | Gross margin, cash position |
| **Customer** | Voice of Customer | Empathetic, consumer advocate | NPS, satisfaction, loyalty |

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                  Frontend (NextJS)                       │
│         Mission Control · Agent Dashboard · KG           │
├─────────────────────────────────────────────────────────┤
│                  API Layer (FastAPI)                      │
│           REST + WebSocket · Agent Endpoints              │
├─────────────────────────────────────────────────────────┤
│               Agent Communication Bus                    │
│    Direct · Broadcast · Discussion · Debate · Escalation │
├───────────────┬──────────────┬──────────────────────────┤
│  Agent Memory │ Shared Memory│   Long-Term Memory       │
│  (Private)    │ (Redis)      │   (Qdrant/Chroma)        │
├───────────────┴──────────────┴──────────────────────────┤
│              Decision Engine (LangGraph)                  │
│     Replenishment · Promotion · Daily Ops Workflows      │
├─────────────────────────────────────────────────────────┤
│             Human Approval Layer                         │
│       Critical actions require store owner approval       │
├──────────────┬──────────────┬───────────────────────────┤
│  PostgreSQL  │    Neo4j     │        Qdrant             │
│  (Operations)│ (Knowledge   │  (Vector Memory)          │
│              │   Graph)     │                           │
└──────────────┴──────────────┴───────────────────────────┘
```

---

## 📁 Project Structure

```
KiranaAI/
├── docs/                              # Architecture & planning
│   ├── architecture.md                # System design
│   ├── ARCHITECTURE_NOTE.md           # Out-of-the-box product architecture
│   ├── CONNECTORS.md                  # Connector framework & how to add one
│   ├── INFRASTRUCTURE.md              # Docker Compose & deployment
│   ├── SPRINT_PLANS.md                # Sprint implementation plan
│   └── SCALING_ROADMAP.md             # Single store → multi-vertical
│
├── backend/                           # FastAPI + Python
│   ├── app/
│   │   ├── agents/                    # 8 specialized agents + base + registry
│   │   ├── communication/             # Message bus, debate framework
│   │   ├── connectors/                # Data-source connector framework (REST, CSV, sensor, DB)
│   │   ├── memory/                    # Private, shared, long-term, KG
│   │   ├── evaluation/                # 5-level evaluation framework
│   │   ├── models/                    # SQLAlchemy data models
│   │   ├── tools/                     # Agent tools (POS, weather, etc.)
│   │   ├── api/                       # REST + WebSocket endpoints
│   │   └── workflows/                 # LangGraph workflow orchestration
│   ├── demo_data/                     # Sample CSVs for connector demos
│   ├── docker-compose.yml             # All services
│   ├── Dockerfile
│   └── pyproject.toml
│
├── frontend/                          # NextJS + TypeScript + Tailwind
│   └── src/
│       ├── app/                       # App Router pages
│       │   ├── onboarding/            # Guided customer setup wizard
│       │   ├── connectors/            # Data Sources hub (connect, upload, stream)
│       │   ├── command-center/        # Store Command Center
│       │   ├── agents/                # Agent Dashboard + Detail
│       │   ├── conversations/         # Agent Conversations
│       │   ├── knowledge/             # Knowledge Graph (React Flow)
│       │   ├── inventory/             # Inventory Center
│       │   ├── procurement/           # Procurement Center
│       │   ├── customers/             # Customer Intelligence
│       │   ├── decisions/             # Decision Review Center
│       │   └── evaluations/           # Agent Evaluation Center
│       ├── components/                # Reusable UI components
│       ├── store/                     # Zustand state management
│       ├── lib/                       # API client + WebSocket
│       └── types/                     # TypeScript type definitions
│
└── reference/                         # Cloned reference repos
    ├── LEADSupplyChainProject/        # Supply chain agent patterns
    ├── ai-hedge-fund/                 # Multi-agent architecture
    ├── A2A/                           # Agent-to-agent protocol
    ├── awesome-supply-chain/          # Domain knowledge
    └── ontology/                      # Supply chain ontology
```

---

## 🧭 Out-of-the-Box Experience

KiranaAI ships as a packaged solution a store owner can self-onboard into:

1. **Guided setup** (`/onboarding`) — store profile → pick data sources →
   connection tests → watch the first data flow in → land in the Command Center.
   First-time visitors are routed here automatically.
2. **Data Sources hub** (`/connectors`) — connect and manage sources: REST
   APIs (POS/commerce), CSV/Excel uploads, IoT sensor streams (with live
   telemetry + threshold alerts), and ERP/WMS databases. Mocked connectors ship
   today; real ones implement the same interface (see `docs/CONNECTORS.md`).
3. **Operate** — Command Center dashboards, agent debates, decision approvals,
   alerts and recommendations, all driven by the digital twin.

The connector framework lives at `backend/app/connectors/` and is exposed via
`/api/connectors` (catalog, create/test/sync, CSV upload, activity feed).

---

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ (frontend)
- Python 3.11+ (backend)
- Docker & Docker Compose (optional, for the full stack)

### One-command hosted demo (frontend only)
The UI runs entirely on simulated data — perfect for showing customers,
partners, or investors with zero infrastructure:

```bash
cd frontend && npm install && npm run dev   # http://localhost:3000
```

### Backend, lightweight (no Docker)
Runs on SQLite with in-process fallbacks for Redis/Neo4j/Qdrant:

```bash
cd backend
pip install -e ".[dev]"
DATABASE_URL=sqlite+aiosqlite:///./kirana.db uvicorn app.main:app --reload
# API docs at http://localhost:8000/docs — try POST /api/connectors/upload
# with demo_data/pos_sales_sample.csv
```

### Full stack (Docker)
```bash
cd backend
cp .env.example .env
docker-compose up -d          # PostgreSQL, Neo4j, Qdrant, Redis
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

Then point the frontend at it: `cp frontend/.env.example frontend/.env.local`
(sets `NEXT_PUBLIC_API_URL=http://localhost:8000`).

### Tests
```bash
cd backend && python -m pytest   # 87 tests, coverage gate at 80%
cd frontend && npm run typecheck && npm run build
```

---

## ☁️ Deploying the Demo

| Target | How |
|--------|-----|
| **Vercel** (recommended for demos) | Import the repo, set root directory to `frontend/`. No env vars needed — the app runs in demo mode. |
| **Azure Static Web Apps / App Service** | Deploy `frontend/` as a Node app (`npm run build && npm start`). |
| **Docker (full stack)** | `backend/docker-compose.yml` brings up API + databases; deploy the frontend alongside with `NEXT_PUBLIC_API_URL` pointing at the API. |

See `docs/ARCHITECTURE_NOTE.md` for the hosting model and the path from
mocked connectors to live integrations.

---

## 📋 Sprint Plan

| Sprint | Focus | Duration |
|--------|-------|----------|
| **Sprint 1** | Core agent runtime, Store Manager + Demand Forecast + Inventory agents, memory layer, communication bus, FastAPI backend | 2 weeks |
| **Sprint 2** | Extended agents (Procurement, Merchandising, Marketing, Financial, Customer), debate framework, Knowledge Graph, NextJS frontend | 2 weeks |
| **Sprint 3** | 5-level evaluation framework, learning loop, human-in-the-loop approvals, observability, end-to-end demo | 2 weeks |

---

## 🔬 Agent Evaluation (5 Levels)

1. **Outcome Evaluation** — Did the agent achieve the business outcome?
2. **Reasoning Evaluation** — Decision quality, logical consistency, hallucination rate
3. **Collaboration Evaluation** — Communication quality, conflict resolution, debate participation
4. **Human Feedback** — Store owner rates usefulness, trust, accuracy
5. **Self-Reflection** — Agent retrospective after major decisions

### Learning Loop
```
Decision → Outcome → Evaluation → Reflection → Memory Update → Future Improvement
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | NextJS 14, TypeScript, Tailwind, React Flow, Zustand |
| Backend | FastAPI, Python 3.11+ |
| Agents | LangGraph, LangChain |
| Database | PostgreSQL |
| Knowledge Graph | Neo4j |
| Vector Memory | Qdrant / Chroma |
| Cache | Redis |
| Models | Claude, GPT, Ollama (local) |
| Infrastructure | Docker Compose |

---

## 🗺️ Scaling Roadmap

| Phase | Scope | Scale |
|-------|-------|-------|
| Phase 1 | Single neighborhood store | 1 store |
| Phase 2 | Multi-store network | 10-50 stores |
| Phase 3 | Multi-vertical (grocery, pharmacy, restaurant) | 100+ stores |
| Phase 4 | Commerce marketplace | 1000+ stores |

---

## 📚 Reference Architectures

This project draws from:
- [A2A Protocol](https://github.com/a2aproject/A2A) — Agent-to-agent communication
- [AI Hedge Fund](https://github.com/virattt/ai-hedge-fund) — Multi-agent specialist architecture
- [LEAD Supply Chain](https://github.com/Apoorav1/LEADSupplyChainProject) — Supply chain agent workflows
- [IOF Supply Chain Ontology](https://github.com/iofoundry/ontology) — Domain entity modeling
- [Awesome Supply Chain](https://github.com/kishorkukreja/awesome-supply-chain) — Algorithm & tool selection

---

## 📄 License

Proprietary — All rights reserved.

---

*KiranaAI: The future operating system for commerce.*
