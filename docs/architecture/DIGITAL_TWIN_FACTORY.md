# Digital Twin Factory Architecture

> Model Routing Architecture for KiranaAI Digital Twin Factory

## Overview

The Digital Twin Factory is a reusable framework for generating domain-specific
digital twins (grocery first, then pharmacy, restaurant, warehouse, etc.) with
a hybrid model routing architecture.

## Module Structure

```
backend/app/digital_twin/
├── __init__.py                    # DigitalTwinFactory orchestrator
├── models.py                      # Shared Pydantic models
├── model_router/                  # Routes tasks to Ollama/Codex/Opus
│   ├── router.py                  # ModelRouter service
│   └── rules.py                   # Configurable routing rules
├── domain_registry/               # Domain YAML configs
│   ├── registry.py                # DomainRegistry service
│   └── domains/grocery.yaml       # Grocery reference domain
├── ontology/                      # Ontology discovery & review
│   └── builder.py                 # OntologyBuilder (Ollama → Opus)
├── entity_factory/                # TwinEntity creation
│   ├── twin_entity.py             # Generic TwinEntity base
│   └── factory.py                 # EntityFactory
├── relationship_service/          # Graph relationships (wraps KnowledgeGraph)
│   └── service.py                 # RelationshipService
├── event_service/                 # Event-driven state changes
│   └── service.py                 # EventService (append-only, idempotent)
├── state_engine/                  # State management
│   └── engine.py                  # StateEngine (current/historical/what-if)
├── memory_factory/                # Memory layer setup
│   └── factory.py                 # MemoryFactory (wraps existing memory)
├── simulation/                    # Simulation plugins
│   ├── factory.py                 # SimulationFactory + SimulationPlugin ABC
│   └── plugins/grocery.py         # 7 grocery simulations
├── agent_factory/                 # Agent generation from config
│   └── factory.py                 # AgentFactory + AgentSpec templates
├── evaluation_factory/            # Evaluation wiring
│   └── factory.py                 # EvaluationFactory (wraps EvaluationService)
└── api/                           # REST endpoints
    └── router.py                  # /digital-twin/* and /model-router/*
```

## Model Routing Strategy

| Provider | Use Case | Risk | Cost | Latency |
|----------|----------|------|------|---------|
| **Ollama** | Entity extraction, semantic tagging, context compression, local RAG | Low | $0 | ~600-1000ms |
| **Codex** | MVP scaffolding, API/UI prototypes, test generation | Low-Medium | ~$0.02 | ~1500-2000ms |
| **Opus** | Production code, architecture review, security, complex reasoning | High-Critical | ~$0.10-0.15 | ~4000-5000ms |

## Integration Points

The Digital Twin Factory integrates with existing app services:
- **AgentRegistry** — generated agents register through the existing registry
- **MessageBus** — twin events that need agent awareness flow through the bus
- **SharedMemory / LongTermMemory** — wrapped (not replaced) by MemoryFactory
- **KnowledgeGraph** — wrapped by RelationshipService for twin relationships
- **EvaluationService** — extended by EvaluationFactory for twin-specific dimensions

## Persistence

New SQLAlchemy models in `backend/app/models/digital_twin.py`:
- `twin_entities` — entity state storage
- `twin_events` — append-only event log
- `twin_relationships` — graph relationships (SQL mirror)
- `simulation_runs` — simulation execution records
- `routing_decisions` — model routing audit log

## Frontend

- **Digital Twin page** (`/digital-twin`) — entity overview, simulations, domain config
- **Model Router page** (`/model-router`) — routing decisions, cost/latency, strategy overview
- Zustand store with mock data for development
- Navigation added to Sidebar
