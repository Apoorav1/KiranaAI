from __future__ import annotations

from collections.abc import AsyncIterator
from dataclasses import dataclass

from fastapi import Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import Settings, get_settings
from app.digital_twin import DigitalTwinFactory


@dataclass(slots=True)
class AppServices:
    settings: Settings
    digital_twin: DigitalTwinFactory


def get_services(request: Request) -> AppServices:
    return request.app.state.services


async def get_session() -> AsyncIterator[AsyncSession]:
    from app.models.database import get_db_session

    async for session in get_db_session():
        yield session


__all__ = ["AppServices", "get_services", "get_session", "get_settings"]
