"""Evaluation Factory — wires evaluation for digital twin agents.

Wraps the existing EvaluationService to provide twin-specific
evaluation dimensions and feedback loops.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from app.evaluation.evaluator import EvaluationService


@dataclass
class TwinEvaluationConfig:
    """Configuration for evaluating a digital twin agent."""

    agent_name: str
    outcome_weight: float = 0.35
    reasoning_weight: float = 0.20
    collaboration_weight: float = 0.15
    human_feedback_weight: float = 0.15
    self_reflection_weight: float = 0.15
    threshold: float = 0.72
    custom_dimensions: dict[str, float] = field(default_factory=dict)


class EvaluationFactory:
    """Creates evaluation configurations for digital twin agents.

    Wraps the existing 5-level EvaluationService, adding twin-specific
    dimensions like simulation accuracy, ontology adherence, and
    digital twin model correctness.
    """

    def __init__(self, evaluation_service: EvaluationService | None = None) -> None:
        self._evaluation_service = evaluation_service
        self._configs: dict[str, TwinEvaluationConfig] = {}

    def create_config(
        self,
        agent_name: str,
        threshold: float = 0.72,
        custom_dimensions: dict[str, float] | None = None,
    ) -> TwinEvaluationConfig:
        """Create an evaluation config for a twin agent."""
        config = TwinEvaluationConfig(
            agent_name=agent_name,
            threshold=threshold,
            custom_dimensions=custom_dimensions or {},
        )
        self._configs[agent_name] = config
        return config

    def get_config(self, agent_name: str) -> TwinEvaluationConfig | None:
        """Retrieve evaluation config for a specific agent."""
        return self._configs.get(agent_name)

    async def evaluate(
        self,
        agent_name: str,
        decision_context: dict[str, Any],
    ) -> dict[str, Any]:
        """Evaluate an agent's decision using the configured service.

        Falls back to a stub result if EvaluationService is not connected.
        """
        config = self._configs.get(agent_name)
        if config is None:
            config = self.create_config(agent_name)

        if self._evaluation_service is not None:
            # TODO: Delegate to real EvaluationService with twin-specific context
            pass

        return {
            "agent_name": agent_name,
            "threshold": config.threshold,
            "status": "stub — connect to EvaluationService",
            "context": decision_context,
        }
