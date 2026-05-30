from __future__ import annotations

from app.agents.base import AgentDecision, BaseAgent
from app.tools.procurement_tools import build_purchase_order_payload, select_supplier


class ProcurementAgent(BaseAgent):
    async def _decide(self, thought: dict) -> AgentDecision:
        context = thought["context"]
        suppliers = context.get("suppliers", [])
        product = context.get("product", {})
        quantity = float(context.get("reorder_quantity", 0.0))
        supplier = select_supplier(suppliers) or {"id": None, "name": "unassigned", "rating": 0.0}
        po = build_purchase_order_payload(product, supplier, quantity, self.name)
        return AgentDecision(
            agent_name=self.name,
            summary=f"Draft PO for {quantity} units from {supplier.get('name', 'unknown supplier')}",
            rationale="Selected the highest rated supplier with lowest lead time and built a purchase order payload.",
            confidence=0.71,
            requires_approval=po.get("total_cost", 0.0) > float(context.get("approval_limit", 5000.0)),
            payload={"purchase_order": po, "selected_supplier": supplier},
        )
