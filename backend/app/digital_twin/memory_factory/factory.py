"""Memory Factory — wraps existing memory services for digital twin use."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from app.memory.long_term import LongTermMemory
    from app.memory.shared_memory import SharedMemory


@dataclass
class TwinMemoryLayers:
    """Three-layer memory structure for a digital twin agent.

    - agent_memory: Private per-agent episodic memory
    - shared_memory: Shared store-level state (Redis)
    - long_term_memory: Organizational semantic memory (Qdrant)
    """

    agent_namespace: str
    shared_memory: SharedMemory | None = None
    long_term_memory: LongTermMemory | None = None

    async def remember(self, key: str, value: Any) -> None:
        """Store a value in shared memory under the agent's namespace."""
        if self.shared_memory is not None:
            await self.shared_memory.set_state(self.agent_namespace, key, value)

    async def recall(self, key: str) -> Any:
        """Retrieve a value from shared memory."""
        if self.shared_memory is not None:
            return await self.shared_memory.get_state(self.agent_namespace, key)
        return None

    async def search_memory(self, query: str, limit: int = 5) -> list[dict[str, Any]]:
        """Semantic search across long-term memory."""
        if self.long_term_memory is not None:
            return await self.long_term_memory.search(query, limit=limit)
        return []

    async def store_long_term(
        self, text: str, metadata: dict[str, Any] | None = None
    ) -> None:
        """Add a document to long-term semantic memory."""
        if self.long_term_memory is not None:
            await self.long_term_memory.add_document(
                text=text,
                metadata=metadata or {},
            )


class MemoryFactory:
    """Creates memory layers for digital twin agents.

    Wraps the existing SharedMemory (Redis) and LongTermMemory (Qdrant)
    services, providing namespaced access per agent.
    """

    def __init__(
        self,
        shared_memory: SharedMemory | None = None,
        long_term_memory: LongTermMemory | None = None,
    ) -> None:
        self._shared = shared_memory
        self._long_term = long_term_memory

    def create_for_agent(self, agent_name: str) -> TwinMemoryLayers:
        """Create a namespaced memory stack for a twin agent."""
        return TwinMemoryLayers(
            agent_namespace=f"twin:{agent_name}",
            shared_memory=self._shared,
            long_term_memory=self._long_term,
        )
