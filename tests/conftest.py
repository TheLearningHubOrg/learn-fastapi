from collections.abc import Iterator

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import SecretStr

from app.config import Settings
from app.main import create_app

API_KEY = "test-key"


@pytest.fixture
def settings() -> Settings:
    # _env_file=None: tests must not depend on a developer's local .env file.
    return Settings(_env_file=None, environment="test", api_key=SecretStr(API_KEY))


@pytest.fixture
def app(settings: Settings) -> FastAPI:
    # A fresh app per test means a fresh repository: no state leaks between tests.
    return create_app(settings)


@pytest.fixture
def client(app: FastAPI) -> Iterator[TestClient]:
    # The `with` block runs the lifespan; without it request.state is empty.
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def auth() -> dict[str, str]:
    return {"X-API-Key": API_KEY}
