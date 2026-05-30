from __future__ import annotations

from app.agents.base import AgentDecision, BaseAgent


class MerchandisingAgent(BaseAgent):
    async def _decide(self, thought: dict) -> AgentDecision:
        context = thought["context"]
        category = context.get("category", "grocery")
        elasticity = float(context.get("price_elasticity", 1.2))
        discount = 0.05 if elasticity < 1 else 0.1
        return AgentDecision(
            agent_name=self.name,
            summary=f"Launch {int(discount * 100)}% promotion for {category}",
            rationale="Promotion depth matched category elasticity and neighborhood demand profile.",
            confidence=0.68,
            payload={"category": category, "discount": discount, "display_theme": "value-led"},
        )
