"""Relationship Service — wraps the existing KnowledgeGraph for twin relationships."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from app.memory.knowledge_graph import KnowledgeGraph


class RelationshipService:
    """Manages graph relationships between digital twin entities.

    Wraps the existing KnowledgeGraph (Neo4j) service to store
    twin-specific relationships like:
    - Customer PURCHASED Product
    - Vendor SUPPLIES Product
    - Product LOCATED_IN Shelf
    - Product SUBSTITUTES Product
    - Promotion INFLUENCES Product
    - Agent RECOMMENDED Decision
    """

    def __init__(self, knowledge_graph: KnowledgeGraph | None = None) -> None:
        self._kg = knowledge_graph
        self._local_relationships: list[dict[str, Any]] = []

    async def add_relationship(
        self,
        source_id: str,
        target_id: str,
        relationship_type: str,
        domain: str = "",
        properties: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Create a relationship between two entities.

        If KnowledgeGraph is available, stores in Neo4j.
        Always records locally for in-memory access.
        """
        rel = {
            "source_id": source_id,
            "target_id": target_id,
            "type": relationship_type,
            "domain": domain,
            "properties": properties or {},
        }
        self._local_relationships.append(rel)

        if self._kg is not None:
            await self._kg.add_relationship(
                source_id=source_id,
                target_id=target_id,
                relationship_type=relationship_type,
                properties=properties or {},
            )

        return rel

    async def get_relationships(
        self,
        entity_id: str,
        relationship_type: str | None = None,
    ) -> list[dict[str, Any]]:
        """Get all relationships for an entity, optionally filtered by type."""
        results = [
            r for r in self._local_relationships
            if r["source_id"] == entity_id or r["target_id"] == entity_id
        ]
        if relationship_type:
            results = [r for r in results if r["type"] == relationship_type]
        return results

    async def remove_relationship(
        self, source_id: str, target_id: str, relationship_type: str
    ) -> bool:
        """Remove a specific relationship."""
        before = len(self._local_relationships)
        self._local_relationships = [
            r for r in self._local_relationships
            if not (
                r["source_id"] == source_id
                and r["target_id"] == target_id
                and r["type"] == relationship_type
            )
        ]
        return len(self._local_relationships) < before
