from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.deps import AppServices, get_services
from app.workflows.festival_planning import run_festival_planning

router = APIRouter(prefix="/debates", tags=["debates"])


class DebateStartRequest(BaseModel):
    topic: str
    participants: list[str]
    sender: str = "store_manager"
    body: str


class DebateAdvanceRequest(BaseModel):
    sender: str
    body: str


class FestivalPlanRequest(BaseModel):
    festival: str = "Diwali"
    product_sku: str = "MILK-500"
    context: dict = Field(default_factory=dict)


@router.get("")
async def list_debates(services: AppServices = Depends(get_services)) -> list[dict]:
    return [session.model_dump(mode="json") for session in services.debates.list()]


@router.get("/{session_id}")
async def get_debate(session_id: str, services: AppServices = Depends(get_services)) -> dict:
    session = services.debates.get(session_id)
    if session is None:
        raise HTTPException(status_code=404, detail=f"Debate '{session_id}' not found")
    return session.model_dump(mode="json")


@router.post("")
async def start_debate(request: DebateStartRequest, services: AppServices = Depends(get_services)) -> dict:
    session = await services.debates.start(request.topic, request.participants, request.sender, request.body)
    return session.model_dump(mode="json")


@router.post("/{session_id}/advance")
async def advance_debate(session_id: str, request: DebateAdvanceRequest, services: AppServices = Depends(get_services)) -> dict:
    if services.debates.get(session_id) is None:
        raise HTTPException(status_code=404, detail=f"Debate '{session_id}' not found")
    session = await services.debates.advance(session_id, request.sender, request.body)
    return session.model_dump(mode="json")


@router.post("/festival-plan")
async def festival_plan(request: FestivalPlanRequest, services: AppServices = Depends(get_services)) -> dict:
    return await run_festival_planning(
        registry=services.registry,
        debates=services.debates,
        knowledge_graph=services.knowledge_graph,
        session_factory=services.session_factory,
        festival=request.festival,
        product_sku=request.product_sku,
        context=request.context,
    )
