from datetime import UTC, datetime
from decimal import Decimal

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.dependencies import get_repository
from app.repository import Item


class StubRepository:
    """Replaces ItemRepository through dependency_overrides; no lifespan state needed."""

    async def list(self, *, offset: int, limit: int, tag: str | None = None, q: str | None = None):
        now = datetime(2026, 1, 1, tzinfo=UTC)
        item = Item(id=99, title="Stubbed", price=Decimal("1.00"), created_at=now, updated_at=now)
        return [item], 1


def test_dependency_override_replaces_repository(app: FastAPI) -> None:
    app.dependency_overrides[get_repository] = StubRepository
    try:
        with TestClient(app) as client:
            body = client.get("/api/v1/items").json()
    finally:
        app.dependency_overrides.clear()
    assert body["total"] == 1
    assert body["items"][0]["title"] == "Stubbed"


def test_api_key_comes_from_app_settings(app: FastAPI) -> None:
    with TestClient(app) as client:
        wrong = client.delete("/api/v1/items/1", headers={"X-API-Key": "change-me"})
        right = client.delete("/api/v1/items/1", headers={"X-API-Key": "test-key"})
    assert wrong.status_code == 401
    assert right.status_code == 204
