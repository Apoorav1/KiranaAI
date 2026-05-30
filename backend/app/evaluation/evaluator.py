from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import async_sessionmaker

from app.evaluation.collaboration import evaluate_collaboration
from app.evaluation.human_feedback import evaluate_human_feedback
from app.evaluation.outcome import evaluate_outcome
from app.evaluation.reasoning import evaluate_reasoning
from app.evaluation.self_reflection import evaluate_self_reflection
from app.models.evaluation import EvaluationRecord


class LevelScore(BaseModel):
    level: str
    score: float
    notes: str


class EvaluationSummary(BaseModel):
    agent_name: str
    total_score: float
    threshold_passed: bool
    retrospective_required: bool
    levels: list[LevelScore] = Field(default_factory=list)


class EvaluationService:
    def __init__(self, threshold: float, session_factory: async_sessionmaker):
        self.threshold = threshold
        self._session_factory = session_factory
        self._weights = {
            "outcome": 0.35,
            "reasoning": 0.20,
            "collaboration": 0.15,
            "human_feedback": 0.15,
            "self_reflection": 0.15,
        }

    async def evaluate(self, agent_name: str, payload: dict[str, Any], decision_id: str | None = None) -> EvaluationSummary:
        levels = [
            LevelScore.model_validate(evaluate_outcome(payload)),
            LevelScore.model_validate(evaluate_reasoning(payload)),
            LevelScore.model_validate(evaluate_collaboration(payload)),
            LevelScore.model_validate(evaluate_human_feedback(payload)),
            LevelScore.model_validate(evaluate_self_reflection(payload)),
        ]
        total = round(sum(self._weights[level.level] * level.score for level in levels), 3)
        retrospective_required = payload.get("major_decision", False) or total < self.threshold
        summary = EvaluationSummary(
            agent_name=agent_name,
            total_score=total,
            threshold_passed=total >= self.threshold,
            retrospective_required=retrospective_required,
            levels=levels,
        )
        await self._persist(summary, payload, decision_id)
        return summary

    async def _persist(self, summary: EvaluationSummary, payload: dict[str, Any], decision_id: str | None) -> None:
        async with self._session_factory() as session:
            session.add(
                EvaluationRecord(
                    agent_name=summary.agent_name,
                    decision_id=decision_id,
                    total_score=summary.total_score,
                    threshold_passed=summary.threshold_passed,
                    retrospective_required=summary.retrospective_required,
                    level_scores={level.level: level.score for level in summary.levels},
                    details={"levels": [level.model_dump() for level in summary.levels], "payload": payload},
                )
            )
            await session.commit()
