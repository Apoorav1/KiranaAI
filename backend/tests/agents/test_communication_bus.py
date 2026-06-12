from __future__ import annotations

import asyncio

from app.communication.bus import MessageBus, MessagePersistence
from app.communication.messages import MessagePriority, MessageType, TaskStatus


async def _started_bus(session_factory) -> MessageBus:
    bus = MessageBus(MessagePersistence(session_factory))
    await bus.start()
    return bus


async def test_direct_message_is_dispatched_to_recipient_queue(session_factory) -> None:
    bus = await _started_bus(session_factory)
    try:
        bus.register_agent("store_manager")
        inventory_queue = bus.register_agent("inventory")

        sent = await bus.send_direct("store_manager", "inventory", "check milk stock")
        received = await asyncio.wait_for(inventory_queue.get(), timeout=2.0)

        assert received.message_id == sent.message_id
        assert received.message_type == MessageType.direct
    finally:
        await bus.stop()


async def test_broadcast_reaches_all_other_registered_agents(session_factory) -> None:
    bus = await _started_bus(session_factory)
    try:
        bus.register_agent("store_manager")
        inventory_queue = bus.register_agent("inventory")
        forecast_queue = bus.register_agent("demand_forecast")

        await bus.broadcast("store_manager", "morning briefing at 9am")

        received_inventory = await asyncio.wait_for(inventory_queue.get(), timeout=2.0)
        received_forecast = await asyncio.wait_for(forecast_queue.get(), timeout=2.0)
        assert received_inventory.body == received_forecast.body == "morning briefing at 9am"
    finally:
        await bus.stop()


async def test_listeners_receive_dispatch_events(session_factory) -> None:
    bus = await _started_bus(session_factory)
    events: list[dict] = []
    done = asyncio.Event()

    async def listener(event: dict) -> None:
        events.append(event)
        done.set()

    try:
        bus.add_listener(listener)
        bus.register_agent("inventory")
        await bus.send_direct("store_manager", "inventory", "ping")
        await asyncio.wait_for(done.wait(), timeout=2.0)
        assert events[0]["event"] == "agent_message"
        assert events[0]["message"]["body"] == "ping"
    finally:
        await bus.stop()


async def test_discussion_room_collects_messages(session_factory) -> None:
    bus = await _started_bus(session_factory)
    try:
        bus.register_agent("store_manager")
        bus.register_agent("financial")
        room = await bus.create_discussion_room("festival stock plan", ["store_manager", "financial"])
        message = await bus.post_discussion(room.room_id, "store_manager", "proposing 20% extra dairy stock")
        assert message.room_id == room.room_id
        assert room.messages == [message.message_id]
    finally:
        await bus.stop()


async def test_escalation_creates_session_with_urgent_priority(session_factory) -> None:
    bus = await _started_bus(session_factory)
    try:
        bus.register_agent("financial")
        message = await bus.escalate(
            "inventory",
            "financial",
            "PO exceeds approval limit",
            metadata={"reason": "budget_exceeded"},
        )
        assert message.priority == MessagePriority.urgent
        assert message.task_status == TaskStatus.needs_approval
        assert message.metadata["escalation_id"]
    finally:
        await bus.stop()


async def test_history_filters_by_sender_or_recipient(session_factory) -> None:
    bus = MessageBus(MessagePersistence(session_factory))
    await bus.send_direct("store_manager", "inventory", "first")
    await bus.send_direct("inventory", "financial", "second")
    await bus.broadcast("marketing", "third")

    inventory_history = await bus.history(agent_name="inventory")
    bodies = {message.body for message in inventory_history}
    assert bodies == {"first", "second"}

    full_history = await bus.history(limit=2)
    assert len(full_history) == 2
