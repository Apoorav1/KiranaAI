from __future__ import annotations

from app.agents.base import AgentDecision, BaseAgent


class CustomerAgent(BaseAgent):
    async def _decide(self, thought: dict) -> AgentDecision:
        context = thought["context"]
        loyalty_tier = context.get("loyalty_tier", "standard")
        retention_offer = "double_points" if loyalty_tier in {"gold", "platinum"} else "welcome_coupon"
        return AgentDecision(
            agent_name=self.name,
            summary=f"Recommend {retention_offer}",
            rationale="Customer action chosen from loyalty tier and recent engagement cues.",
            confidence=0.66,
            payload={"retention_offer": retention_offer, "segment": loyalty_tier},
        )
