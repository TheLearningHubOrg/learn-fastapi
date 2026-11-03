"""Application factory and the module-level ``app`` that uvicorn imports."""

import logging
import time
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import Settings, get_settings
from app.errors import DomainError, domain_error_handler
from app.middleware import RequestContextMiddleware
from app.repository import ItemRepository
from app.routers import items, system

logger = logging.getLogger("app")


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[dict[str, Any]]:
    settings: Settings = app.state.settings
    repository = ItemRepository()
    if settings.seed_demo_data:
        await repository.seed_demo()
    logger.info("startup complete (%s)", settings.environment)
    # Everything yielded here is copied into request.state for each request.
    yield {"repository": repository, "started_at": time.monotonic()}
    logger.info("shutdown complete")


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or get_settings()
    app = FastAPI(
        title=settings.name,
        version=settings.version,
        lifespan=lifespan,
        # Hide the interactive docs in production; keep the schema for clients.
        docs_url=None if settings.environment == "production" else "/docs",
        redoc_url=None,
    )
    app.state.settings = settings

    # Middleware added last runs first: RequestContext wraps CORS wraps the app.
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_methods=["GET", "POST", "PATCH", "DELETE"],
        allow_headers=["Content-Type", "X-API-Key", "X-Request-ID"],
        expose_headers=["X-Request-ID", "Location"],
    )
    app.add_middleware(RequestContextMiddleware)
    app.add_exception_handler(DomainError, domain_error_handler)

    app.include_router(system.router)
    app.include_router(items.router, prefix=settings.api_prefix)
    return app


app = create_app()
