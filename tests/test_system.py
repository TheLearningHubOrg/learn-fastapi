from fastapi.testclient import TestClient


def test_health_reports_version_and_environment(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["version"] == "1.0.0"
    assert body["environment"] == "test"
    assert body["uptime_seconds"] >= 0


def test_sync_handler_runs_in_worker_thread(client: TestClient) -> None:
    body = client.get("/runtime").json()
    assert body["handler_thread"].startswith("AnyIO worker thread")


def test_request_id_is_generated_when_missing(client: TestClient) -> None:
    response = client.get("/health")
    assert len(response.headers["x-request-id"]) == 32
    assert response.headers["server-timing"].startswith("app;dur=")


def test_safe_request_id_is_echoed(client: TestClient) -> None:
    response = client.get("/health", headers={"X-Request-ID": "trace-123"})
    assert response.headers["x-request-id"] == "trace-123"


def test_unsafe_request_id_is_replaced(client: TestClient) -> None:
    response = client.get("/health", headers={"X-Request-ID": "bad id;<script>"})
    assert response.headers["x-request-id"] != "bad id;<script>"


def test_openapi_schema_lists_item_routes(client: TestClient) -> None:
    schema = client.get("/openapi.json").json()
    assert "/api/v1/items" in schema["paths"]
    assert "Page_ItemRead_" in schema["components"]["schemas"]
