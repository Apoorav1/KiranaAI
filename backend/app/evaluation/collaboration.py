from __future__ import annotations

from typing import Any


def evaluate_collaboration(payload: dict[str, Any]) -> dict[str, Any]:
    participants = max(int(payload.get("participants", 1) or 1), 1)
    messages = int(payload.get("messages_sent", 0) or 0)
    score = min(1.0, (messages / participants) / 3.0)
    return {"level": "collaboration", "score": round(score, 3), "notes": "Collaboration scored from message volume and participant coverage."}
