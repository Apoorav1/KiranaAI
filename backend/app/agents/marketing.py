from __future__ import annotations

from app.agents.base import AgentDecision, BaseAgent


class MarketingAgent(BaseAgent):
    async def _decide(self, thought: dict) -> AgentDecision:
        context = thought["context"]
        discount = float(context.get("discount", 0.0))
        channel = "whatsapp" if discount >= 0.1 else "in-store"
        return AgentDecision(
            agent_name=self.name,
            summary=f"Run {channel} campaign",
            rationale="Selected the highest-reach low-cost channel based on offer attractiveness.",
            confidence=0.7,
            payload={"channel": channel, "headline": f"Save {int(discount * 100)}% today", "discount": discount},
        )
