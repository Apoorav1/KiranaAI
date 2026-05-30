from __future__ import annotations

from app.agents.base import AgentDecision, BaseAgent
from app.tools.analytics import gross_margin


class FinancialAgent(BaseAgent):
    async def _decide(self, thought: dict) -> AgentDecision:
        context = thought["context"]
        cash_available = float(context.get("cash_available", 10000.0))
        total_cost = float(context.get("total_cost", context.get("purchase_order", {}).get("total_cost", 0.0)))
        price = float(context.get("price", 0.0))
        cost = float(context.get("cost", context.get("unit_cost", 0.0)))
        margin = gross_margin(price, cost)
        approved = total_cost <= cash_available and margin >= float(context.get("minimum_margin", 0.12))
        return AgentDecision(
            agent_name=self.name,
            summary="Approve financial request" if approved else "Reject financial request",
            rationale="Checked cash availability, gross margin, and minimum operating threshold.",
            confidence=0.8,
            requires_approval=not approved,
            payload={"approved": approved, "margin": margin, "cash_available": cash_available},
        )
