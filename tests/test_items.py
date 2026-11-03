import logging

import pytest
from fastapi.testclient import TestClient

ITEMS = "/api/v1/items"


def test_list_returns_seeded_items_in_a_page(client: TestClient) -> None:
    body = client.get(ITEMS).json()
    assert body["total"] == 2
    assert body["limit"] == 20
    assert [item["id"] for item in body["items"]] == [1, 2]


def test_decimal_fields_serialize_as_strings(client: TestClient) -> None:
    item = client.get(f"{ITEMS}/1").json()
    assert item["price"] == "49.99"
    assert item["final_price"] == "49.99"


def test_filter_by_tag_and_search(client: TestClient) -> None:
    assert client.get(ITEMS, params={"tag": "pydantic"}).json()["total"] == 1
    assert client.get(ITEMS, params={"q": "field"}).json()["items"][0]["id"] == 1


def test_page_size_is_capped_by_settings(client: TestClient) -> None:
    assert client.get(ITEMS, params={"limit": 5000}).json()["limit"] == 100


def test_create_requires_api_key(client: TestClient) -> None:
    response = client.post(ITEMS, json={"title": "No key", "price": "1.00"})
    assert response.status_code == 401
    assert response.headers["www-authenticate"] == "ApiKey"


def test_create_then_read(client: TestClient, auth: dict[str, str]) -> None:
    payload = {
        "title": "  Async Python  ",
        "price": "30.00",
        "tags": ["Async", "async"],
        "discount_percent": 10,
    }
    created = client.post(ITEMS, json=payload, headers=auth)
    assert created.status_code == 201
    body = created.json()
    assert body["title"] == "Async Python"
    assert body["tags"] == ["async"]
    assert body["final_price"] == "27.00"
    assert created.headers["location"].endswith(f"{ITEMS}/{body['id']}")
    assert client.get(f"{ITEMS}/{body['id']}").json() == body


def test_duplicate_title_is_conflict(client: TestClient, auth: dict[str, str]) -> None:
    response = client.post(ITEMS, json={"title": "fastapi field guide", "price": "5"}, headers=auth)
    assert response.status_code == 409
    assert response.json() == {
        "detail": "an item titled 'fastapi field guide' already exists",
        "code": "duplicate_title",
    }


def test_patch_applies_only_sent_fields(client: TestClient, auth: dict[str, str]) -> None:
    response = client.patch(f"{ITEMS}/2", json={"discount_percent": 50}, headers=auth)
    assert response.status_code == 200
    body = response.json()
    assert body["title"] == "Pydantic Pocket Reference"
    assert body["final_price"] == "9.75"
    assert body["updated_at"] >= body["created_at"]


def test_delete_then_404(client: TestClient, auth: dict[str, str]) -> None:
    assert client.delete(f"{ITEMS}/1", headers=auth).status_code == 204
    missing = client.get(f"{ITEMS}/1")
    assert missing.status_code == 404
    assert missing.json()["code"] == "item_not_found"


def test_yield_dependency_teardown_logs_audit(
    client: TestClient, auth: dict[str, str], caplog: pytest.LogCaptureFixture
) -> None:
    with caplog.at_level(logging.INFO, logger="app.audit"):
        client.post(ITEMS, json={"title": "Audit me", "price": "2.50"}, headers=auth)
        client.delete(f"{ITEMS}/3", headers=auth)
    # TestClient returns only after the ASGI call finishes, which includes the
    # code after `yield` in get_audit_trail.
    assert [r.getMessage() for r in caplog.records] == [
        "audit: created item 3",
        "audit: deleted item 3",
    ]
