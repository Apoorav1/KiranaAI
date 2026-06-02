"""Model Router service — decides which model provider to use for a task."""

from __future__ import annotations

from app.digital_twin.model_router.rules import DEFAULT_ROUTING_RULES, RoutingRule
from app.digital_twin.models import (
    ModelProvider,
    RiskLevel,
    RoutingDecision,
)


class ModelRouter:
    """Routes tasks to the right model provider based on configurable rules.

    Uses the principle: right model for the right task.
    - Ollama: private, repetitive, low-risk, context-heavy tasks
    - Codex: fast MVP implementation, scaffolding, iteration
    - Opus: production code, architecture, security, complex reasoning
    """

    def __init__(
        self,
        rules: list[RoutingRule] | None = None,
        default_provider: ModelProvider = ModelProvider.OLLAMA,
    ) -> None:
        self._rules = rules or DEFAULT_ROUTING_RULES
        self._default_provider = default_provider
        self._decision_log: list[RoutingDecision] = []

    def route(self, task_type: str, risk_level: RiskLevel = RiskLevel.LOW) -> RoutingDecision:
        """Determine which model provider should handle a task.

        Args:
            task_type: The type of task (e.g., "entity_extraction", "mvp_scaffolding").
            risk_level: The risk level of the task.

        Returns:
            A RoutingDecision with the selected provider and reasoning.
        """
        for rule in self._rules:
            if rule.matches(task_type, risk_level):
                decision = RoutingDecision(
                    task_type=task_type,
                    selected_provider=rule.provider,
                    reason=rule.reason,
                    risk_level=risk_level,
                    fallback_providers=rule.fallback_providers,
                    estimated_cost=rule.estimated_cost,
                    estimated_latency_ms=rule.estimated_latency_ms,
                )
                self._decision_log.append(decision)
                return decision

        # Fallback to default
        decision = RoutingDecision(
            task_type=task_type,
            selected_provider=self._default_provider,
            reason=f"No rule matched; using default provider ({self._default_provider})",
            risk_level=risk_level,
        )
        self._decision_log.append(decision)
        return decision

    @property
    def decision_history(self) -> list[RoutingDecision]:
        """Return all routing decisions made so far."""
        return list(self._decision_log)

    @property
    def rules(self) -> list[RoutingRule]:
        """Return the current routing rules."""
        return list(self._rules)
