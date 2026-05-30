from __future__ import annotations

from typing import Any


def evaluate_outcome(payload: dict[str, Any]) -> dict[str, Any]:
    explicit = payload.get("outcome_score")
    if explicit is not None:
        score = float(explicit)
    else:
        achieved = float(payload.get("achieved", 0))
        target = max(float(payload.get("target", 1) or 1), 1.0)
        score = max(0.0, min(1.0, achieved / target))
    return {
        "level": "outcome",
        "score": round(score, 3),
        "notes": payload.get("outcome_notes", "Outcome assessed from delivered vs target state."),
    }
