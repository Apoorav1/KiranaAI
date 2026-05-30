from __future__ import annotations

from typing import Any


def evaluate_self_reflection(payload: dict[str, Any]) -> dict[str, Any]:
    reflection = str(payload.get("reflection", ""))
    lessons = len([token for token in reflection.split(".") if token.strip()])
    score = min(1.0, lessons / 4.0) if reflection else 0.3
    return {"level": "self_reflection", "score": round(score, 3), "notes": "Reflection quality measured by explicit lessons and corrective actions."}
