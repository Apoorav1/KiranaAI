from __future__ import annotations

from app.agents.base import AgentDecision, BaseAgent
from app.tools.inventory_tools import calculate_reorder_quantity, inventory_health


class InventoryAgent(BaseAgent):
    async def _decide(self, thought: dict) -> AgentDecision:
        context = thought["context"]
        quantity_on_hand = float(context.get("quantity_on_hand", 0.0))
        forecast_units = float(context.get("forecast_units", context.get("baseline_forecast", 0.0)))
        safety_stock = float(context.get("safety_stock", 5.0))
        reorder_point = float(context.get("reorder_point", 10.0))
        lead_time_days = int(context.get("lead_time_days", 2))
        reorder_qty = calculate_reorder_quantity(quantity_on_hand, forecast_units, lead_time_days, safety_stock)
        health = inventory_health(quantity_on_hand, reorder_point, safety_stock)
        return AgentDecision(
            agent_name=self.name,
            summary=f"Inventory status is {health['status']}",
            rationale="Compared on-hand stock against reorder point, safety stock, and lead-time demand.",
            confidence=0.79,
            requires_approval=reorder_qty > 0,
            payload={"reorder_quantity": reorder_qty, "inventory_health": health},
        )
