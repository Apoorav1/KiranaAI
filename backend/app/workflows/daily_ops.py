from __future__ import annotations

from typing import Any, TypedDict

try:
    from langgraph.graph import END, START, StateGraph
except ImportError:  # pragma: no cover
    StateGraph = None
    START = END = None

from app.agents.registry import AgentRegistry


class DailyOpsState(TypedDict, total=False):
    anomalies: list[dict]
    morning_briefing: dict
    recommendations: dict
    customer_actions: dict


async def _briefing(state: dict[str, Any], registry: AgentRegistry) -> dict[str, Any]:
    result = await registry.get("store_manager").act({**state, "workflow": "daily_ops"})
    return {**state, "morning_briefing": result.model_dump(mode="json")}


async def _inventory(state: dict[str, Any], registry: AgentRegistry) -> dict[str, Any]:
    result = await registry.get("inventory").act(state)
    return {**state, "recommendations": result.model_dump(mode="json")}


async def _customer(state: dict[str, Any], registry: AgentRegistry) -> dict[str, Any]:
    result = await registry.get("customer").act(state)
    return {**state, "customer_actions": result.model_dump(mode="json")}


def build_daily_ops_workflow(registry: AgentRegistry):
    if StateGraph is None:
        return None

    async def briefing_node(state: dict[str, Any]) -> dict[str, Any]:
        return await _briefing(state, registry)

    async def inventory_node(state: dict[str, Any]) -> dict[str, Any]:
        return await _inventory(state, registry)

    async def customer_node(state: dict[str, Any]) -> dict[str, Any]:
        return await _customer(state, registry)

    graph = StateGraph(DailyOpsState)
    graph.add_node("briefing", briefing_node)
    graph.add_node("inventory", inventory_node)
    graph.add_node("customer", customer_node)
    graph.add_edge(START, "briefing")
    graph.add_edge("briefing", "inventory")
    graph.add_edge("inventory", "customer")
    graph.add_edge("customer", END)
    return graph.compile()


async def run_daily_ops(registry: AgentRegistry, initial_state: dict[str, Any]) -> dict[str, Any]:
    workflow = build_daily_ops_workflow(registry)
    if workflow is not None:
        return await workflow.ainvoke(initial_state)
    state = await _briefing(initial_state, registry)
    state = await _inventory(state, registry)
    return await _customer(state, registry)
