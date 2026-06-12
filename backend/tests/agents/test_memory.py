from __future__ import annotations

from app.memory import AgentMemory, KnowledgeGraph, LongTermMemory, SharedMemory


async def test_agent_memory_remember_and_snapshot(session_factory) -> None:
    memory = AgentMemory("inventory", session_factory)
    await memory.remember("watchlist", ["MILK-500"])
    snapshot = await memory.get_snapshot()
    assert snapshot["watchlist"] == ["MILK-500"]
    assert snapshot["episodes"] == []


async def test_agent_memory_episodes_are_capped_at_fifty(session_factory) -> None:
    memory = AgentMemory("inventory", session_factory)
    for index in range(55):
        await memory.append_episode({"index": index})
    snapshot = await memory.get_snapshot()
    assert len(snapshot["episodes"]) == 50
    assert snapshot["episodes"][-1]["index"] == 54
    assert snapshot["episodes"][0]["index"] == 5


async def test_agent_memory_is_isolated_per_agent(session_factory) -> None:
    inventory_memory = AgentMemory("inventory", session_factory)
    forecast_memory = AgentMemory("demand_forecast", session_factory)
    await inventory_memory.remember("key", "inventory-value")
    await forecast_memory.remember("key", "forecast-value")
    assert (await inventory_memory.get_snapshot())["key"] == "inventory-value"
    assert (await forecast_memory.get_snapshot())["key"] == "forecast-value"


async def test_shared_memory_namespaced_state_and_events() -> None:
    shared = SharedMemory("redis://localhost:63990/0")
    await shared.set_state("inventory", "MILK-500", {"on_hand": 22})
    assert await shared.get_state("inventory", "MILK-500") == {"on_hand": 22}
    assert await shared.get_state("inventory", "missing", "default") == "default"

    total = await shared.increment("forecast", "refresh_count", 2.0)
    assert total == 2.0
    assert await shared.increment("forecast", "refresh_count") == 3.0

    await shared.append_event("shared", {"agent": "inventory", "decision": "reorder"})
    snapshot = await shared.snapshot("shared")
    assert snapshot["events"][-1]["decision"] == "reorder"
    await shared.close()


async def test_long_term_memory_add_and_search_ranking() -> None:
    memory = LongTermMemory("http://localhost:63330", "kirana_test_memory")
    await memory.add_document("milk demand spiked during festival week", {"agent": "demand_forecast"})
    await memory.add_document("supplier delayed rice shipment by two days", {"agent": "procurement"})

    results = await memory.search("milk demand festival", limit=2)
    assert len(results) == 2
    assert "milk" in results[0]["text"]
    assert results[0]["score"] >= results[1]["score"]


async def test_knowledge_graph_fallback_stores_entities_and_relations() -> None:
    graph = KnowledgeGraph("bolt://localhost:63870", "neo4j", "wrong-password")
    await graph.add_entity("prod-milk", "Product", {"name": "Toned Milk 500ml"})
    await graph.add_entity("sup-dairy", "Supplier", {"name": "City Dairy"})
    await graph.relate("sup-dairy", "SUPPLIES", "prod-milk", {"lead_time_days": 1})

    neighbors = await graph.query_neighbors("sup-dairy")
    assert neighbors == [{"relation": "SUPPLIES", "target": "prod-milk", "lead_time_days": 1}]
    assert await graph.query_neighbors("unknown") == []
    await graph.close()
