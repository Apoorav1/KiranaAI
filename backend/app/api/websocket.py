from __future__ import annotations

import asyncio

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter(tags=["websocket"])


@router.websocket("/ws/agents")
async def agents_stream(websocket: WebSocket) -> None:
    await websocket.accept()
    services = websocket.app.state.services
    queue = await services.notifications.subscribe()
    try:
        while True:
            event = await queue.get()
            await websocket.send_json(event)
    except WebSocketDisconnect:
        pass
    finally:
        await services.notifications.unsubscribe(queue)
