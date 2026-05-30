from __future__ import annotations

from typing import Any, TypedDict

try:
    from langgraph.graph import END, START, StateGraph
except ImportError:  # pragma: no cover
    StateGraph = None
    START = END = None

from app.agents.registry import AgentRegistry


class PromotionState(TypedDict, total=False):
    category: str
    price_elasticity: float
    cash_available: float
    minimum_margin: float
    merchandising: dict
    marketing: dict
    financial: dict


async def _merchandising(state: dict[str, Any], registry: AgentRegistry) -> dict[str, Any]:
    result = await registry.get("merchandising").act(state)
    return {**state, **result.decision.payload, "merchandising": result.model_dump(mode="json")}


async def _marketing(state: dict[str, Any], registry: AgentRegistry) -> dict[str, Any]:
    result = await registry.get("marketing").act(state)
    return {**state, **result.decision.payload, "marketing": result.model_dump(mode="json")}


async def _financial(state: dict[str, Any], registry: AgentRegistry) -> dict[str, Any]:
    result = await registry.get("financial").act(state)
    return {**state, "financial": result.model_dump(mode="json")}


def build_promotion_workflow(registry: AgentRegistry):
    if StateGraph is None:
        return None

    async def merchandising_node(state: dict[str, Any]) -> dict[str, Any]:
        return await _merchandising(state, registry)

    async def marketing_node(state: dict[str, Any]) -> dict[str, Any]:
        return await _marketing(state, registry)

    async def financial_node(state: dict[str, Any]) -> dict[str, Any]:
        return await _financial(state, registry)

    graph = StateGraph(PromotionState)
    graph.add_node("merchandising", merchandising_node)
    graph.add_node("marketing", marketing_node)
    graph.add_node("financial", financial_node)
    graph.add_edge(START, "merchandising")
    graph.add_edge("merchandising", "marketing")
    graph.add_edge("marketing", "financial")
    graph.add_edge("financial", END)
    return graph.compile()


async def run_promotion(registry: AgentRegistry, initial_state: dict[str, Any]) -> dict[str, Any]:
    workflow = build_promotion_workflow(registry)
    if workflow is not None:
        return await workflow.ainvoke(initial_state)
    state = await _merchandising(initial_state, registry)
    state = await _marketing(state, registry)
    return await _financial(state, registry)
