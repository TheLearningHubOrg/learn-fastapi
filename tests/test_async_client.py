"""Async tests with httpx2.AsyncClient and ASGITransport.

ASGITransport sends requests straight into the app but does not run the
lifespan, so anything the lifespan normally provides must come from a
dependency override instead.
"""

import httpx2
import pytest
from fastapi import FastAPI

from app.dependencies import get_repository
from app.repository import ItemRepository


@pytest.mark.anyio
async def test_async_client_with_overridden_repository(app: FastAPI) -> None:
    repo = ItemRepository()
    await repo.seed_demo()
    app.dependency_overrides[get_repository] = lambda: repo

    transport = httpx2.ASGITransport(app=app)
    async with httpx2.AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/api/v1/items", params={"tag": "book"})

    assert response.status_code == 200
    assert response.json()["total"] == 2


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"
