from __future__ import annotations

from typing import Any


def evaluate_human_feedback(payload: dict[str, Any]) -> dict[str, Any]:
    rating = payload.get("human_rating")
    if rating is None:
        score = 0.5
        notes = "No human feedback captured; neutral baseline applied."
    else:
        score = max(0.0, min(1.0, float(rating) / 5.0))
        notes = payload.get("human_feedback_notes", "Human review integrated.")
    return {"level": "human_feedback", "score": round(score, 3), "notes": notes}
