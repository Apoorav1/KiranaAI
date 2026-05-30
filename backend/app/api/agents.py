from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.deps import AppServices, get_services
from app.workflows import run_daily_ops, run_promotion, run_replenishment

router = APIRouter(prefix="/agents", tags=["agents"])


class AgentTriggerRequest(BaseModel):
    agent_id: str
    task: str
    context: dict = Field(default_factory=dict)


@router.get("")
async def list_agents(services: AppServices = Depends(get_services)) -> list[dict]:
    return services.registry.cards()


@router.post("")
async def trigger_agent(request: AgentTriggerRequest, services: AppServices = Depends(get_services)) -> dict:
    context = {**request.context, "task": request.task}
    if request.agent_id == "store_manager" and request.context.get("workflow") == "replenishment":
        result = await run_replenishment(services.registry, context)
        return {"workflow": "replenishment", "result": result}
    if request.agent_id == "store_manager" and request.context.get("workflow") == "promotion":
        result = await run_promotion(services.registry, context)
        return {"workflow": "promotion", "result": result}
    if request.agent_id == "store_manager" and request.context.get("workflow") == "daily_ops":
        result = await run_daily_ops(services.registry, context)
        return {"workflow": "daily_ops", "result": result}
    try:
        agent = services.registry.get(request.agent_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=f"Agent '{request.agent_id}' not found") from exc
    result = await agent.act(context)
    return result.model_dump(mode="json")


@router.get("/{agent_id}/conversations")
async def get_conversations(agent_id: str, services: AppServices = Depends(get_services)) -> list[dict]:
    history = await services.bus.history(agent_name=agent_id)
    return [message.model_dump(mode="json") for message in history]
