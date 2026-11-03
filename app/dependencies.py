"""Dependencies: everything a path operation needs, resolved per request."""

import logging
import secrets
from collections.abc import AsyncIterator
from typing import Annotated

from fastapi import Depends, HTTPException, Query, Request, Security, status
from fastapi.security import APIKeyHeader

from app.config import Settings
from app.repository import ItemRepository

logger = logging.getLogger("app.audit")


def get_app_settings(request: Request) -> Settings:
    # create_app() stores the Settings it was built with, so tests that build
    # an app with custom settings see those settings here.
    return request.app.state.settings


SettingsDep = Annotated[Settings, Depends(get_app_settings)]


def get_repository(request: Request) -> ItemRepository:
    # The lifespan yields {"repository": ...}; Starlette copies that state
    # into every request's scope, so request.state.repository is the same object.
    return request.state.repository


RepositoryDep = Annotated[ItemRepository, Depends(get_repository)]


class Pagination:
    """Class dependency: FastAPI reads __init__ parameters as query parameters."""

    def __init__(
        self,
        settings: SettingsDep,
        limit: Annotated[int, Query(ge=1, description="Page size")] = 20,
        offset: Annotated[int, Query(ge=0, description="Rows to skip")] = 0,
    ) -> None:
        self.limit = min(limit, settings.max_page_size)
        self.offset = offset


PaginationDep = Annotated[Pagination, Depends()]

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


async def require_api_key(
    settings: SettingsDep,
    api_key: Annotated[str | None, Security(api_key_header)],
) -> None:
    expected = settings.api_key.get_secret_value()
    # compare_digest takes the same time whether the first or last byte differs.
    if api_key is None or not secrets.compare_digest(api_key, expected):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="missing or invalid API key",
            headers={"WWW-Authenticate": "ApiKey"},
        )


async def get_audit_trail() -> AsyncIterator[list[str]]:
    """Yield dependency: setup before ``yield``, teardown after the response is sent."""
    events: list[str] = []
    yield events
    # Default scope ("request"): this runs after the response has gone out,
    # so slow work here does not add latency for the client.
    for event in events:
        logger.info("audit: %s", event)


AuditDep = Annotated[list[str], Depends(get_audit_trail)]
