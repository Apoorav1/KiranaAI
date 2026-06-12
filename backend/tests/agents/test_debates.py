from __future__ import annotations

from app.communication.debate import DebateManager, DebateStage
from app.config import Settings
from app.graph_sync import supplier_candidates_from_graph, sync_catalog_to_graph
from app.memory import KnowledgeGraph
from app.models.decision import Decision
from app.seed import seed_demo_data
from app.workflows import run_festival_planning
from sqlalchemy import select


async def test_debate_progresses_through_stages_to_approval(runtime) -> None:
    debates = DebateManager(runtime.bus)
    session = await debates.start("festival stock", ["store_manager", "financial"], "store_manager", "proposal")
    assert session.stage == DebateStage.proposal
    assert debates.get(session.session_id) is session
    assert debates.list() == [session]

    for sender, body in [
        ("financial", "challenge"),
        ("store_manager", "counter"),
        ("financial", "risk"),
        ("store_manager", "consensus"),
    ]:
        session = await debates.advance(session.session_id, sender, body)
    assert session.stage == DebateStage.consensus
    assert session.approved is None

    session = await debates.advance(session.session_id, "store_manager", "approve")
    assert session.stage == DebateStage.approval
    assert session.approved is True
    assert len(session.transcript) == 6
    assert [entry["stage"] for entry in session.transcript][:2] == ["proposal", "challenge"]


async def test_graph_sync_creates_supply_relationships(session_factory) -> None:
    settings = Settings()
    await seed_demo_data(session_factory, settings)
    graph = KnowledgeGraph("bolt://localhost:63870", "neo4j", "unused")

    edges = await sync_catalog_to_graph(session_factory, graph)
    assert edges == 12  # 6 catalog skus x 2 directions

    candidates = await supplier_candidates_from_graph(graph, "MILK-500")
    assert len(candidates) == 1
    assert candidates[0]["supplier_code"] == "SUP-DAIRY"
    assert candidates[0]["rating"] == 4.6

    bread_candidates = await supplier_candidates_from_graph(graph, "BREAD-400")
    assert {candidate["supplier_code"] for candidate in bread_candidates} == {"SUP-DAIRY", "SUP-FMCG"}

    await graph.close()


async def test_festival_planning_debate_produces_persisted_trade_plan(runtime, session_factory) -> None:
    """Sprint 2 demo: festival week planning combines five agents into one trade plan."""
    settings = Settings()
    await seed_demo_data(session_factory, settings)
    graph = KnowledgeGraph("bolt://localhost:63870", "neo4j", "unused")
    await sync_catalog_to_graph(session_factory, graph)
    debates = DebateManager(runtime.bus)

    result = await run_festival_planning(
        registry=runtime.registry,
        debates=debates,
        knowledge_graph=graph,
        session_factory=session_factory,
        festival="Diwali",
        product_sku="MILK-500",
    )

    debate = result["debate"]
    assert debate["approved"] is True
    senders = {entry["sender"] for entry in debate["transcript"]}
    assert {"store_manager", "demand_forecast", "inventory", "procurement", "financial"} <= senders

    plan = result["plan"]
    assert plan["forecast_units"] > 0
    assert plan["reorder_quantity"] > 0
    # The supplier option came from the knowledge graph, not the request context.
    assert plan["supplier_options"][0]["supplier_code"] == "SUP-DAIRY"
    assert plan["purchase_order"]["total_cost"] > 0
    assert plan["finance"]["approved"] is True

    async with session_factory() as db_session:
        decision = await db_session.get(Decision, result["decision_id"])
    assert decision is not None
    assert decision.decision_type == "trade_plan"
    assert decision.payload["transcript"] == debate["transcript"]


async def test_festival_planning_handles_unknown_product(runtime, session_factory) -> None:
    graph = KnowledgeGraph("bolt://localhost:63870", "neo4j", "unused")
    debates = DebateManager(runtime.bus)
    result = await run_festival_planning(
        registry=runtime.registry,
        debates=debates,
        knowledge_graph=graph,
        session_factory=session_factory,
        festival="Holi",
        product_sku="UNKNOWN-SKU",
        context={"baseline_forecast": 10.0, "quantity_on_hand": 50.0},
    )
    assert result["plan"]["reorder_quantity"] == 0.0
    assert result["plan"]["supplier_options"] == []


async def test_decisions_query_returns_trade_plans(runtime, session_factory) -> None:
    settings = Settings()
    await seed_demo_data(session_factory, settings)
    graph = KnowledgeGraph("bolt://localhost:63870", "neo4j", "unused")
    await sync_catalog_to_graph(session_factory, graph)
    debates = DebateManager(runtime.bus)
    await run_festival_planning(
        registry=runtime.registry,
        debates=debates,
        knowledge_graph=graph,
        session_factory=session_factory,
        festival="Diwali",
        product_sku="OIL-1L",
    )
    async with session_factory() as db_session:
        rows = (await db_session.execute(select(Decision).where(Decision.decision_type == "trade_plan"))).scalars().all()
    assert len(rows) == 1
