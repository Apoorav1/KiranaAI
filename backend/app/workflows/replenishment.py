from __future__ import annotations

from typing import Any, TypedDict

try:
    from langgraph.graph import END, START, StateGraph
except ImportError:  # pragma: no cover
    StateGraph = None
    START = END = None

from app.agents.registry import AgentRegistry


class ReplenishmentState(TypedDict, total=False):
    sales_history: list[dict]
    weather: dict
    product: dict
    suppliers: list[dict]
    quantity_on_hand: float
    safety_stock: float
    reorder_point: float
    lead_time_days: int
    approval_limit: float
    forecast_units: float
    reorder_quantity: float
    purchase_order: dict
    financial: dict
    approval: dict


async def _forecast(state: dict[str, Any], registry: AgentRegistry) -> dict[str, Any]:
    result = await registry.get("demand_forecast").act(state)
    return {**state, **result.decision.payload, "forecast": result.model_dump(mode="json")}


async def _inventory(state: dict[str, Any], registry: AgentRegistry) -> dict[str, Any]:
    result = await registry.get("inventory").act(state)
    payload = result.decision.payload
    return {**state, "reorder_quantity": payload.get("reorder_quantity", 0.0), "inventory_review": result.model_dump(mode="json")}


async def _procurement(state: dict[str, Any], registry: AgentRegistry) -> dict[str, Any]:
    result = await registry.get("procurement").act(state)
    payload = result.decision.payload
    purchase_order = payload.get("purchase_order", {})
    return {**state, "purchase_order": purchase_order, "total_cost": purchase_order.get("total_cost", 0.0), "procurement_review": result.model_dump(mode="json")}


async def _finance(state: dict[str, Any], registry: AgentRegistry) -> dict[str, Any]:
    result = await registry.get("financial").act(state)
    return {**state, "financial": result.model_dump(mode="json"), "approval": result.decision.payload}


def build_replenishment_workflow(registry: AgentRegistry):
    if StateGraph is None:
        return None

    async def forecast_node(state: dict[str, Any]) -> dict[str, Any]:
        return await _forecast(state, registry)

    async def inventory_node(state: dict[str, Any]) -> dict[str, Any]:
        return await _inventory(state, registry)

    async def procurement_node(state: dict[str, Any]) -> dict[str, Any]:
        return await _procurement(state, registry)

    async def financial_node(state: dict[str, Any]) -> dict[str, Any]:
        return await _finance(state, registry)

    graph = StateGraph(ReplenishmentState)
    graph.add_node("forecast", forecast_node)
    graph.add_node("inventory", inventory_node)
    graph.add_node("procurement", procurement_node)
    graph.add_node("financial", financial_node)
    graph.add_edge(START, "forecast")
    graph.add_edge("forecast", "inventory")
    graph.add_edge("inventory", "procurement")
    graph.add_edge("procurement", "financial")
    graph.add_edge("financial", END)
    return graph.compile()


async def run_replenishment(registry: AgentRegistry, initial_state: dict[str, Any]) -> dict[str, Any]:
    workflow = build_replenishment_workflow(registry)
    if workflow is not None:
        return await workflow.ainvoke(initial_state)
    state = await _forecast(initial_state, registry)
    state = await _inventory(state, registry)
    state = await _procurement(state, registry)
    return await _finance(state, registry)
