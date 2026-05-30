# KiranaAI Backend

Production-oriented FastAPI scaffolding for KiranaAI, an AI-native operating system for neighborhood commerce.

## Highlights
- Multi-agent backend with registry-driven agent discovery
- A2A-inspired agent cards, context IDs, task lifecycle, and communication bus
- LangGraph-ready workflows for replenishment, promotions, and daily operations
- PostgreSQL + SQLAlchemy + Alembic persistence
- Redis shared memory, Qdrant long-term memory, Neo4j knowledge graph integrations
- WebSocket activity stream for real-time agent telemetry
- Docker Compose stack for local development

## Quick start
```bash
cd backend
cp .env.example .env
docker compose up --build
```

App endpoints:
- API docs: `http://localhost:8000/docs`
- Agent card: `http://localhost:8000/.well-known/agent-card.json`
- Neo4j: `http://localhost:7474`
- Qdrant: `http://localhost:6333/dashboard`

## Environment
All runtime configuration lives in `.env`. The default compose setup provisions:
- PostgreSQL
- Redis
- Qdrant
- Neo4j
- FastAPI app

## Suggested next steps
1. Replace heuristic agent logic with model-backed chains/tools.
2. Add domain-specific Alembic revisions as the schema evolves.
3. Plug in POS, ERP, and messaging providers.
4. Add unit and workflow tests for store-specific operating policies.
