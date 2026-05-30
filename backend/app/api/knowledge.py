from __future__ import annotations

from fastapi import APIRouter, Depends, Query

from app.deps import AppServices, get_services

router = APIRouter(prefix="/knowledge", tags=["knowledge"])


@router.get("")
async def get_neighbors(entity_id: str = Query(...), services: AppServices = Depends(get_services)) -> dict:
    neighbors = await services.knowledge_graph.query_neighbors(entity_id)
    return {"entity_id": entity_id, "neighbors": neighbors}
