# KiranaAI Infrastructure

This document defines the baseline infrastructure for local development and the path to production scaling.

## 1. Local Development Stack

KiranaAI should run locally with Docker Compose and expose a complete single-store environment.

### 1.1 Services

| Service | Purpose | Default port |
| --- | --- | --- |
| FastAPI backend | APIs, agent runtime, message bus, approvals | `8000` |
| PostgreSQL | transactional system of record | `5432` |
| Neo4j | knowledge graph | `7474`, `7687` |
| Qdrant | vector memory | `6333` |
| Redis | cache, streams, coordination | `6379` |
| Next.js frontend | Mission Control UI | `3000` |

## 2. Local Setup Flow

1. clone the repository,
2. create `.env` from `.env.example`,
3. run `docker compose up --build`,
4. initialize the database and graph schema,
5. open the UI and backend docs.

## 3. Environment Variables

| Variable | Example | Purpose |
| --- | --- | --- |
| `APP_ENV` | `development` | environment mode |
| `API_PORT` | `8000` | FastAPI bind port |
| `WEB_PORT` | `3000` | Next.js bind port |
| `POSTGRES_DB` | `kiranaai` | database name |
| `POSTGRES_USER` | `kiranaai` | database user |
| `POSTGRES_PASSWORD` | `kiranaai_dev` | database password |
| `DATABASE_URL` | `postgresql+psycopg://kiranaai:kiranaai_dev@postgres:5432/kiranaai` | backend DB URL |
| `REDIS_URL` | `redis://redis:6379/0` | cache and bus URL |
| `NEO4J_URI` | `bolt://neo4j:7687` | graph DB URI |
| `NEO4J_USERNAME` | `neo4j` | graph username |
| `NEO4J_PASSWORD` | `password123` | graph password |
| `QDRANT_URL` | `http://qdrant:6333` | vector DB URL |
| `OPENAI_API_KEY` | `...` | model provider key |
| `LANGGRAPH_REDIS_URL` | `redis://redis:6379/1` | LangGraph coordination |
| `DEFAULT_TENANT_ID` | `tenant_demo` | local tenant |
| `DEFAULT_STORE_ID` | `store_001` | local store |

### 3.1 Example `.env`

```dotenv
APP_ENV=development
API_PORT=8000
WEB_PORT=3000
POSTGRES_DB=kiranaai
POSTGRES_USER=kiranaai
POSTGRES_PASSWORD=kiranaai_dev
DATABASE_URL=postgresql+psycopg://kiranaai:kiranaai_dev@postgres:5432/kiranaai
REDIS_URL=redis://redis:6379/0
LANGGRAPH_REDIS_URL=redis://redis:6379/1
NEO4J_URI=bolt://neo4j:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=password123
QDRANT_URL=http://qdrant:6333
DEFAULT_TENANT_ID=tenant_demo
DEFAULT_STORE_ID=store_001
```

## 4. Docker Compose File Specification

```yaml
version: "3.9"

services:
  postgres:
    image: postgres:16
    container_name: kiranaai-postgres
    environment:
      POSTGRES_DB: ${POSTGRES_DB}
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER} -d ${POSTGRES_DB}"]
      interval: 10s
      timeout: 5s
      retries: 5

  redis:
    image: redis:7
    container_name: kiranaai-redis
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

  neo4j:
    image: neo4j:5
    container_name: kiranaai-neo4j
    environment:
      NEO4J_AUTH: ${NEO4J_USERNAME}/${NEO4J_PASSWORD}
    ports:
      - "7474:7474"
      - "7687:7687"
    volumes:
      - neo4j_data:/data
      - neo4j_logs:/logs

  qdrant:
    image: qdrant/qdrant:latest
    container_name: kiranaai-qdrant
    ports:
      - "6333:6333"
    volumes:
      - qdrant_data:/qdrant/storage

  backend:
    build:
      context: .
      dockerfile: Dockerfile.backend
    container_name: kiranaai-backend
    env_file:
      - .env
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
      neo4j:
        condition: service_started
      qdrant:
        condition: service_started
    ports:
      - "8000:8000"
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
    volumes:
      - ./:/app

  frontend:
    build:
      context: .
      dockerfile: Dockerfile.frontend
    container_name: kiranaai-frontend
    env_file:
      - .env
    depends_on:
      - backend
    ports:
      - "3000:3000"
    command: npm run dev -- --hostname 0.0.0.0 --port 3000
    volumes:
      - ./:/app

volumes:
  postgres_data:
  redis_data:
  neo4j_data:
  neo4j_logs:
  qdrant_data:
```

## 5. Suggested Repository Layout

```text
app/                 # FastAPI backend
web/                 # Next.js frontend
infra/               # Compose, migrations, seed data
workers/             # async jobs and LangGraph workers
```

## 6. Backend Runtime Notes

- FastAPI owns the public API and internal agent endpoints.
- LangGraph workers can run in-process first, then split out later.
- Redis can support streams for message bus events.
- PostgreSQL should store decisions, tasks, approvals, and operational facts.

## 7. Health Endpoints

| Endpoint | Purpose |
| --- | --- |
| `/health/live` | process liveness |
| `/health/ready` | dependency readiness |
| `/metrics` | Prometheus metrics |
| `/api/v1/system/status` | service and agent health |

## 8. Initialization Tasks

After first boot:

1. run database migrations,
2. create PostgreSQL extensions if needed,
3. create Neo4j constraints and indexes,
4. create Qdrant collections,
5. seed demo store, products, suppliers, and customers.

### 8.1 Example Qdrant collection bootstrap

```python
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

client = QdrantClient(url="http://qdrant:6333")
client.create_collection(
    collection_name="decisions",
    vectors_config=VectorParams(size=1536, distance=Distance.COSINE),
)
```

## 9. Production Scaling Notes

### 9.1 Stateless app tier

- scale FastAPI horizontally behind an ingress,
- move background jobs to dedicated workers,
- keep agent execution idempotent.

### 9.2 Data tier

- PostgreSQL with managed backups and read replicas,
- Redis managed cluster for HA,
- Neo4j managed cluster or Aura,
- Qdrant clustered deployment for memory search.

### 9.3 Multi-store controls

- tenant-aware routing,
- per-store rate limits,
- approval policies by store,
- isolated secrets and connector credentials.

### 9.4 Observability

- OpenTelemetry traces across agent flows,
- structured logs with `context_id` and `decision_id`,
- SLO dashboards for latency, failures, and approval backlogs.

## 10. Minimum Production Checklist

- secrets stored outside the repo,
- backups and restore tests in place,
- DB migrations automated,
- dependency health checks wired,
- approval audit trail immutable,
- monitoring and alerts configured.
