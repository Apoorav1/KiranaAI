from __future__ import annotations

from app.agents.base import AgentDecision, BaseAgent


class StoreManagerAgent(BaseAgent):
    async def _decide(self, thought: dict) -> AgentDecision:
        context = thought["context"]
        workflow = context.get("workflow", "daily_ops")
        priority = context.get("priority", "normal")
        return AgentDecision(
            agent_name=self.name,
            summary=f"Coordinate {workflow} workflow",
            rationale="Assigned the request to the matching operating workflow and captured execution priority.",
            confidence=0.77,
            requires_approval=workflow in {"replenishment", "promotion"} and priority == "high",
            payload={"workflow": workflow, "priority": priority},
        )
