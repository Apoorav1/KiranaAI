from __future__ import annotations

from collections import defaultdict

try:
    from neo4j import AsyncGraphDatabase
except ImportError:  # pragma: no cover
    AsyncGraphDatabase = None


class KnowledgeGraph:
    def __init__(self, uri: str, username: str, password: str):
        self._uri = uri
        self._username = username
        self._password = password
        self._driver = AsyncGraphDatabase.driver(uri, auth=(username, password)) if AsyncGraphDatabase else None
        self._fallback_nodes: dict[str, dict] = {}
        self._fallback_edges: dict[str, list[dict]] = defaultdict(list)

    async def add_entity(self, entity_id: str, label: str, properties: dict | None = None) -> None:
        properties = properties or {}
        try:
            async with self._driver.session() as session:
                await session.run(
                    f"MERGE (n:{label} {{id: $entity_id}}) SET n += $properties",
                    entity_id=entity_id,
                    properties=properties,
                )
        except Exception:
            self._fallback_nodes[entity_id] = {"label": label, **properties}

    async def relate(self, source_id: str, relation: str, target_id: str, properties: dict | None = None) -> None:
        properties = properties or {}
        try:
            async with self._driver.session() as session:
                await session.run(
                    f"MATCH (a {{id: $source_id}}), (b {{id: $target_id}}) MERGE (a)-[r:{relation}]->(b) SET r += $properties",
                    source_id=source_id,
                    target_id=target_id,
                    properties=properties,
                )
        except Exception:
            self._fallback_edges[source_id].append({"relation": relation, "target": target_id, **properties})

    async def query_neighbors(self, entity_id: str) -> list[dict]:
        try:
            async with self._driver.session() as session:
                result = await session.run(
                    "MATCH (a {id: $entity_id})-[r]->(b) RETURN type(r) AS relation, b.id AS target, properties(r) AS rel_props",
                    entity_id=entity_id,
                )
                return [
                    {"relation": record["relation"], "target": record["target"], **(record["rel_props"] or {})}
                    async for record in result
                ]
        except Exception:
            return list(self._fallback_edges.get(entity_id, []))

    async def close(self) -> None:
        if self._driver is not None:
            await self._driver.close()
