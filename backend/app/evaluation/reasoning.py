from __future__ import annotations

from typing import Any


def evaluate_reasoning(payload: dict[str, Any]) -> dict[str, Any]:
    rationale = str(payload.get("rationale", ""))
    confidence = float(payload.get("confidence", 0.5))
    completeness = min(len(rationale.split()) / 40.0, 1.0)
    score = round((completeness * 0.7) + (confidence * 0.3), 3)
    return {"level": "reasoning", "score": score, "notes": "Reasoning quality inferred from justification completeness and confidence."}
