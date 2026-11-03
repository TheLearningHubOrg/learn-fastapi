"""Operational endpoints: health and runtime information."""

import platform
import threading
import time

from fastapi import APIRouter, Request

from app.dependencies import SettingsDep
from app.schemas import HealthResponse, RuntimeInfo

router = APIRouter(tags=["system"])


@router.get("/health")
async def health(request: Request, settings: SettingsDep) -> HealthResponse:
    return HealthResponse(
        version=settings.version,
        environment=settings.environment,
        uptime_seconds=round(time.monotonic() - request.state.started_at, 3),
    )


@router.get("/runtime")
def runtime() -> RuntimeInfo:
    # A plain `def` handler: FastAPI runs it in a worker thread from AnyIO's
    # pool, so blocking calls here do not stall the event loop.
    return RuntimeInfo(
        python=platform.python_version(),
        handler_thread=threading.current_thread().name,
    )
