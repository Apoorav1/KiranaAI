from __future__ import annotations

from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.database import get_db_session
from app.models.decision import Decision, DecisionStatus

router = APIRouter(prefix="/decisions", tags=["decisions"])


class DecisionRequest(BaseModel):
    decision_id: str | None = None
    decision_type: str = "operational"
    title: str
    description: str
    requested_by_agent: str
    context_id: str = Field(default_factory=lambda: f"ctx-{uuid4().hex[:10]}")
    status: DecisionStatus = DecisionStatus.pending
    approver: str | None = None
    rationale: str | None = None
    payload: dict = Field(default_factory=dict)
    outcome: dict = Field(default_factory=dict)


@router.get("")
async def list_decisions(session: AsyncSession = Depends(get_db_session)) -> list[dict]:
    rows = (await session.execute(select(Decision))).scalars().all()
    return [
        {
            "id": row.id,
            "title": row.title,
            "status": row.status.value,
            "requested_by_agent": row.requested_by_agent,
            "context_id": row.context_id,
        }
        for row in rows
    ]


@router.post("")
async def submit_or_review_decision(payload: DecisionRequest, session: AsyncSession = Depends(get_db_session)) -> dict:
    if payload.decision_id:
        decision = await session.get(Decision, payload.decision_id)
        if decision is None:
            raise HTTPException(status_code=404, detail="Decision not found")
        decision.status = payload.status
        decision.approver = payload.approver
        decision.rationale = payload.rationale
        decision.outcome = payload.outcome
    else:
        decision = Decision(
            decision_type=payload.decision_type,
            title=payload.title,
            description=payload.description,
            requested_by_agent=payload.requested_by_agent,
            context_id=payload.context_id,
            status=payload.status,
            approver=payload.approver,
            rationale=payload.rationale,
            payload=payload.payload,
            outcome=payload.outcome,
        )
        session.add(decision)
    await session.commit()
    await session.refresh(decision)
    return {"id": decision.id, "status": decision.status.value, "approver": decision.approver}
