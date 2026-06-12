from __future__ import annotations

import json
import logging
from collections import defaultdict

try:
    import redis.asyncio as redis
except ImportError:  # pragma: no cover
    redis = None

logger = logging.getLogger(__name__)


class SharedMemory:
    def __init__(self, redis_url: str):
        self._redis_url = redis_url
        self._client = redis.from_url(redis_url, decode_responses=True) if redis else None
        self._fallback: dict[str, dict] = defaultdict(dict)

    async def set_state(self, namespace: str, key: str, value) -> None:
        if self._client:
            try:
                await self._client.hset(namespace, key, json.dumps(value))
                return
            except Exception:
                self._degrade()
        self._fallback[namespace][key] = value

    async def get_state(self, namespace: str, key: str, default=None):
        if self._client:
            try:
                raw = await self._client.hget(namespace, key)
                return default if raw is None else json.loads(raw)
            except Exception:
                self._degrade()
        return self._fallback.get(namespace, {}).get(key, default)

    async def increment(self, namespace: str, key: str, amount: float = 1.0) -> float:
        current = float(await self.get_state(namespace, key, 0.0) or 0.0) + amount
        await self.set_state(namespace, key, current)
        return current

    async def append_event(self, namespace: str, event: dict) -> None:
        existing = list(await self.get_state(namespace, "events", []))
        existing.append(event)
        await self.set_state(namespace, "events", existing[-200:])

    async def snapshot(self, namespace: str) -> dict:
        if self._client:
            try:
                raw = await self._client.hgetall(namespace)
                return {key: json.loads(value) for key, value in raw.items()}
            except Exception:
                self._degrade()
        return dict(self._fallback.get(namespace, {}))

    def _degrade(self) -> None:
        logger.warning("Redis unavailable at %s; falling back to in-process shared memory", self._redis_url)
        self._client = None

    async def close(self) -> None:
        if self._client:
            await self._client.aclose()
