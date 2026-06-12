"""Festival week planning debate workflow (Sprint 2 demo scenario).

Forecast, inventory, procurement, finance, and marketing contribute through
structured debate stages; the store manager issues the consensus trade plan,
which is persisted as a Decision with the transcript as evidence.
"""

from __future__ import annotations

from typing import Any

from sqlalchemy import select
from sqlalchemy.ext.asyncio import async_sessionmaker

from app.agents.registry import AgentRegistry
from app.communication.debate import DebateManager
from app.graph_sync import supplier_candidates_from_graph
from app.memory import KnowledgeGraph
from app.models.decision import Decision, DecisionStatus
from app.models.inventory import InventoryItem
from app.models.product import Product

PARTICIPANTS = ["store_manager", "demand_forecast", "inventory", "procurement", "financial", "marketing"]


async def _load_product_context(session_factory: async_sessionmaker, product_sku: str) -> dict[str, Any]:
    async with session_factory() as session:
        product = (await session.execute(select(Product).where(Product.sku == product_sku))).scalar_one_or_none()
        if product is None:
            return {}
        stock = (
            await session.execute(select(InventoryItem).where(InventoryItem.product_id == product.id))
        ).scalar_one_or_none()
    context: dict[str, Any] = {
        "product": {"id": product.id, "sku": product.sku, "cost": product.cost},
        "price": product.price,
        "cost": product.cost,
    }
    if stock is not None:
        context.update(
            {
                "quantity_on_hand": stock.quantity_on_hand,
                "safety_stock": stock.safety_stock,
                "reorder_point": stock.reorder_point,
                "baseline_forecast": stock.forecast_daily_demand,
            }
        )
    return context


async def run_festival_planning(
    *,
    registry: AgentRegistry,
    debates: DebateManager,
    knowledge_graph: KnowledgeGraph,
    session_factory: async_sessionmaker,
    festival: str,
    product_sku: str,
    context: dict[str, Any] | None = None,
) -> dict[str, Any]:
    state: dict[str, Any] = await _load_product_context(session_factory, product_sku)
    state.update(context or {})
    state.setdefault("lead_time_days", 2)
    state.setdefault("weather", {"demand_factor": 1.2})  # festival uplift proxy
    state["festival"] = festival

    session = await debates.start(
        f"{festival} trade plan for {product_sku}",
        PARTICIPANTS,
        "store_manager",
        f"Open planning for {festival}: target availability and margin for {product_sku}.",
    )

    forecast = await registry.get("demand_forecast").act(state)
    state.update(forecast.decision.payload)
    await debates.advance(session.session_id, "demand_forecast", forecast.decision.summary)

    inventory = await registry.get("inventory").act(state)
    state["reorder_quantity"] = inventory.decision.payload.get("reorder_quantity", 0.0)
    await debates.advance(session.session_id, "inventory", inventory.decision.summary)

    # Knowledge graph informs procurement when no supplier options are supplied.
    if not state.get("suppliers"):
        state["suppliers"] = await supplier_candidates_from_graph(knowledge_graph, product_sku)
    procurement = await registry.get("procurement").act(state)
    purchase_order = procurement.decision.payload.get("purchase_order", {})
    state["purchase_order"] = purchase_order
    state["total_cost"] = purchase_order.get("total_cost", 0.0)
    await debates.advance(session.session_id, "procurement", procurement.decision.summary)

    financial = await registry.get("financial").act(state)
    state["approval"] = financial.decision.payload
    await debates.advance(session.session_id, "financial", financial.decision.summary)

    marketing = await registry.get("marketing").act(state)

    plan = {
        "festival": festival,
        "product_sku": product_sku,
        "forecast_units": state.get("forecast_units"),
        "reorder_quantity": state.get("reorder_quantity"),
        "purchase_order": purchase_order,
        "supplier_options": state.get("suppliers", []),
        "finance": financial.decision.payload,
        "marketing": marketing.decision.payload,
    }
    consensus_summary = (
        f"{festival} plan for {product_sku}: order {plan['reorder_quantity']} units "
        f"({'approved' if plan['finance'].get('approved') else 'flagged'} by finance), "
        f"campaign: {marketing.decision.summary}"
    )
    session = await debates.advance(session.session_id, "store_manager", consensus_summary)

    decision = Decision(
        decision_type="trade_plan",
        title=f"{festival} trade plan: {product_sku}",
        description=consensus_summary,
        requested_by_agent="store_manager",
        context_id=session.session_id,
        status=DecisionStatus.pending,
        rationale=financial.decision.rationale,
        payload={"plan": plan, "transcript": session.transcript},
    )
    async with session_factory() as db_session:
        db_session.add(decision)
        await db_session.commit()
        await db_session.refresh(decision)

    return {
        "debate": session.model_dump(mode="json"),
        "plan": plan,
        "decision_id": decision.id,
        "participants": PARTICIPANTS,
    }
