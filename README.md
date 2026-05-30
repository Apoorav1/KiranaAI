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
│   ├── architecture/
│   │   ├── SYSTEM_ARCHITECTURE.md     # Complete system design
│   │   ├── MULTI_AGENT_ARCHITECTURE.md# All 8 agents detailed
│   │   ├── AGENT_COMMUNICATION_PROTOCOL.md  # A2A-inspired messaging
│   │   ├── MEMORY_ARCHITECTURE.md     # 3-layer memory + knowledge graph
│   │   └── EVALUATION_FRAMEWORK.md    # 5-level agent evaluation
│   ├── INFRASTRUCTURE.md             # Docker Compose & deployment
│   ├── SPRINT_PLANS.md               # 3-sprint implementation plan
│   └── SCALING_ROADMAP.md            # Single store → multi-vertical
│
├── backend/                           # FastAPI + Python
│   ├── app/
│   │   ├── agents/                    # 8 specialized agents + base + registry
│   │   ├── communication/             # Message bus, debate framework
│   │   ├── memory/                    # Private, shared, long-term, KG
│   │   ├── evaluation/                # 5-level evaluation framework
│   │   ├── models/                    # SQLAlchemy data models
│   │   ├── tools/                     # Agent tools (POS, weather, etc.)
│   │   ├── api/                       # REST + WebSocket endpoints
│   │   └── workflows/                 # LangGraph workflow orchestration
│   ├── docker-compose.yml             # All services
│   ├── Dockerfile
│   └── pyproject.toml
│
├── frontend/                          # NextJS + TypeScript + Tailwind
│   └── src/
│       ├── app/                       # 10 pages (App Router)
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

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 18+
- Python 3.11+

### Backend
```bash
cd backend
cp .env.example .env
docker-compose up -d          # Start PostgreSQL, Neo4j, Qdrant, Redis
pip install -e ".[dev]"       # Install dependencies
alembic upgrade head          # Run migrations
uvicorn app.main:app --reload # Start API server
```

### Frontend
```bash
cd frontend
cp .env.example .env.local
npm install
npm run dev                   # Start at http://localhost:3000
```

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
