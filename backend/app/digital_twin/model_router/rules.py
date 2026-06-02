"""Routing rules that map task types and risk levels to model providers."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from app.digital_twin.models import ModelProvider, RiskLevel


@dataclass
class RoutingRule:
    """A single routing rule mapping task patterns to a model provider."""

    task_pattern: str  # regex pattern matched against task_type
    provider: ModelProvider
    reason: str
    max_risk: RiskLevel = RiskLevel.CRITICAL
    fallback_providers: list[ModelProvider] = field(default_factory=list)
    estimated_cost: float | None = None
    estimated_latency_ms: int | None = None

    _RISK_ORDER = {
        RiskLevel.LOW: 0,
        RiskLevel.MEDIUM: 1,
        RiskLevel.HIGH: 2,
        RiskLevel.CRITICAL: 3,
    }

    def matches(self, task_type: str, risk_level: RiskLevel) -> bool:
        """Check if this rule applies to the given task and risk level."""
        if self._RISK_ORDER.get(risk_level, 0) > self._RISK_ORDER.get(self.max_risk, 3):
            return False
        return bool(re.search(self.task_pattern, task_type, re.IGNORECASE))


# ── Default rules (ordered by priority — first match wins) ──────────────

DEFAULT_ROUTING_RULES: list[RoutingRule] = [
    # Opus — production, security, architecture
    RoutingRule(
        task_pattern=r"production_code|architecture_review|security_review|reliability_review",
        provider=ModelProvider.OPUS,
        reason="Production-grade code and security require Opus-level reasoning",
        fallback_providers=[ModelProvider.CODEX],
        estimated_cost=0.15,
        estimated_latency_ms=5000,
    ),
    RoutingRule(
        task_pattern=r"refactoring|complex_agent_design|ontology_quality_review|model_correctness",
        provider=ModelProvider.OPUS,
        reason="Complex reasoning and quality review require Opus",
        fallback_providers=[ModelProvider.CODEX],
        estimated_cost=0.10,
        estimated_latency_ms=4000,
    ),
    RoutingRule(
        task_pattern=r"evaluation_framework|simulation_design|hardening",
        provider=ModelProvider.OPUS,
        reason="Advanced design tasks require Opus depth",
        fallback_providers=[ModelProvider.CODEX],
        estimated_cost=0.12,
        estimated_latency_ms=4500,
    ),

    # Codex — MVP, scaffolding, speed
    RoutingRule(
        task_pattern=r"mvp_scaffolding|initial_implementation|backend_api|frontend_component",
        provider=ModelProvider.CODEX,
        reason="Fast MVP implementation optimized for speed and iteration",
        max_risk=RiskLevel.MEDIUM,
        fallback_providers=[ModelProvider.OPUS],
        estimated_cost=0.02,
        estimated_latency_ms=2000,
    ),
    RoutingRule(
        task_pattern=r"test_generation|simulation_prototype|data_pipeline|agent_prototype|ui_wiring",
        provider=ModelProvider.CODEX,
        reason="Rapid prototyping and test generation",
        max_risk=RiskLevel.MEDIUM,
        fallback_providers=[ModelProvider.OPUS],
        estimated_cost=0.02,
        estimated_latency_ms=1500,
    ),

    # Ollama — local, private, low-risk
    RoutingRule(
        task_pattern=r"dataset_profiling|entity_extraction|ontology_discovery|schema_matching",
        provider=ModelProvider.OLLAMA,
        reason="Local reasoning for private data and ontology work",
        max_risk=RiskLevel.LOW,
        fallback_providers=[ModelProvider.CODEX],
        estimated_cost=0.0,
        estimated_latency_ms=1000,
    ),
    RoutingRule(
        task_pattern=r"semantic_tagging|memory_summarization|context_compression|local_rag",
        provider=ModelProvider.OLLAMA,
        reason="Local model for context-heavy, repetitive tasks",
        max_risk=RiskLevel.LOW,
        fallback_providers=[ModelProvider.CODEX],
        estimated_cost=0.0,
        estimated_latency_ms=800,
    ),
    RoutingRule(
        task_pattern=r"classification|normalization|entity_matching|basic_reflection",
        provider=ModelProvider.OLLAMA,
        reason="Low-risk classification and matching tasks",
        max_risk=RiskLevel.LOW,
        fallback_providers=[ModelProvider.CODEX],
        estimated_cost=0.0,
        estimated_latency_ms=600,
    ),
]
