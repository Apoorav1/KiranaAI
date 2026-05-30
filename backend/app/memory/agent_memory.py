from __future__ import annotations

import logging
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.ext.asyncio import async_sessionmaker

from app.models.agent_state import AgentStateRecord

logger = logging.getLogger(__name__)


class AgentMemory:
    """Private, per-agent memory backed by SQL JSON storage."""

    def __init__(self, agent_name: str, session_factory: async_sessionmaker):
        self.agent_name = agent_name
        self._session_factory = session_factory

    async def remember(self, key: str, value) -> None:
        state = await self._load_or_create()
        memory = dict(state.private_memory)
        memory[key] = value
        await self._save(state, memory)

    async def append_episode(self, episode: dict) -> None:
        state = await self._load_or_create()
        memory = dict(state.private_memory)
        episodes = list(memory.get("episodes", []))
        episodes.append({**episode, "recorded_at": datetime.now(timezone.utc).isoformat()})
        memory["episodes"] = episodes[-50:]
        await self._save(state, memory)

    async def get_snapshot(self) -> dict:
        state = await self._load_or_create()
        return dict(state.private_memory)

    async def _load_or_create(self) -> AgentStateRecord:
        async with self._session_factory() as session:
            stmt = select(AgentStateRecord).where(AgentStateRecord.agent_name == self.agent_name)
            existing = (await session.execute(stmt)).scalar_one_or_none()
            if existing:
                return existing
            state = AgentStateRecord(agent_name=self.agent_name, private_memory={"episodes": []}, agent_card={}, metrics={})
            session.add(state)
            await session.commit()
            await session.refresh(state)
            return state

    async def _save(self, state: AgentStateRecord, memory: dict) -> None:
        async with self._session_factory() as session:
            managed = await session.get(AgentStateRecord, state.id)
            if managed is None:
                logger.warning("Agent state disappeared for %s", self.agent_name)
                return
            managed.private_memory = memory
            managed.last_active_at = datetime.now(timezone.utc)
            await session.commit()
