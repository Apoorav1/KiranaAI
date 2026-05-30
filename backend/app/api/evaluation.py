from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.database import get_db_session
from app.models.evaluation import EvaluationRecord

router = APIRouter(prefix="/evaluations", tags=["evaluations"])


@router.get("")
async def list_evaluations(session: AsyncSession = Depends(get_db_session)) -> list[dict]:
    rows = (await session.execute(select(EvaluationRecord).order_by(EvaluationRecord.created_at.desc()))).scalars().all()
    return [
        {
            "id": row.id,
            "agent_name": row.agent_name,
            "total_score": row.total_score,
            "threshold_passed": row.threshold_passed,
            "retrospective_required": row.retrospective_required,
            "level_scores": row.level_scores,
        }
        for row in rows
    ]
