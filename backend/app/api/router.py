from __future__ import annotations

from fastapi import APIRouter

from app.digital_twin.api import digital_twin_router, model_router_api

api_router = APIRouter()
api_router.include_router(digital_twin_router)
api_router.include_router(model_router_api)
