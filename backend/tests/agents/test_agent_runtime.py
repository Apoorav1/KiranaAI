from __future__ import annotations


async def test_registry_creates_all_eight_agents(runtime) -> None:
    names = {agent.name for agent in runtime.registry.list()}
    assert names == {
        "store_manager",
        "demand_forecast",
        "inventory",
        "procurement",
        "merchandising",
        "marketing",
        "financial",
        "customer",
    }


async def test_agent_cards_and_discovery(runtime) -> None:
    cards = runtime.registry.cards()
    assert len(cards) == 8
    assert all(card["skills"] for card in cards)

    matches = runtime.registry.discover("forecast")
    assert any(card["name"] == "demand_forecast" for card in matches)


async def test_act_pipeline_produces_decision_evaluation_and_memory(runtime) -> None:
    agent = runtime.registry.get("store_manager")
    result = await agent.act({"workflow": "daily_ops", "priority": "normal", "context_id": "ctx-test-1"})

    assert result.decision.agent_name == "store_manager"
    assert "daily_ops" in result.decision.summary
    assert 0.0 <= result.evaluation.total_score <= 1.0
    assert result.reflection
    assert result.context_id == "ctx-test-1"

    snapshot = await agent.memory.get_snapshot()
    assert snapshot["last_decision"]["summary"] == result.decision.summary
    assert len(snapshot["episodes"]) == 1

    shared = await runtime.shared_memory.snapshot("shared")
    assert shared["events"][-1]["agent"] == "store_manager"


async def test_store_manager_flags_high_priority_replenishment_for_approval(runtime) -> None:
    agent = runtime.registry.get("store_manager")
    result = await agent.act({"workflow": "replenishment", "priority": "high"})
    assert result.decision.requires_approval is True


async def test_demand_forecast_combines_history_and_weather(runtime) -> None:
    agent = runtime.registry.get("demand_forecast")
    result = await agent.act(
        {
            "sales_history": [{"sku": "MILK-500", "quantity": 30}, {"sku": "MILK-500", "quantity": 50}],
            "weather": {"demand_factor": 1.1},
        }
    )
    assert result.decision.payload["forecast_units"] == 44.0


async def test_inventory_agent_recommends_reorder_when_stock_is_low(runtime) -> None:
    agent = runtime.registry.get("inventory")
    result = await agent.act(
        {
            "quantity_on_hand": 5.0,
            "forecast_units": 20.0,
            "safety_stock": 10.0,
            "reorder_point": 15.0,
            "lead_time_days": 2,
        }
    )
    assert result.decision.payload["reorder_quantity"] == 45.0
    assert result.decision.payload["inventory_health"]["status"] == "critical"
    assert result.decision.requires_approval is True


async def test_communicate_persists_direct_message(runtime) -> None:
    agent = runtime.registry.get("inventory")
    message = await agent.communicate("store_manager", "milk stock below safety level", context_id="ctx-msg-1")
    assert message.recipients == ["store_manager"]

    history = await runtime.bus.history(agent_name="store_manager")
    assert any(item.message_id == message.message_id for item in history)
