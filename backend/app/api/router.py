from __future__ import annotations

from fastapi import APIRouter

from app.api.agents import router as agents_router
from app.api.decisions import router as decisions_router
from app.api.evaluation import router as evaluation_router
from app.api.inventory import router as inventory_router
from app.api.knowledge import router as knowledge_router
from app.api.orders import router as orders_router
from app.api.websocket import router as websocket_router
from app.digital_twin.api import digital_twin_router, model_router_api

api_router = APIRouter()
api_router.include_router(agents_router)
api_router.include_router(inventory_router)
api_router.include_router(orders_router)
api_router.include_router(decisions_router)
api_router.include_router(evaluation_router)
api_router.include_router(knowledge_router)
api_router.include_router(websocket_router)
api_router.include_router(digital_twin_router)
api_router.include_router(model_router_api)
