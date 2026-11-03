from fastapi.testclient import TestClient

ITEMS = "/api/v1/items"


def _errors(response) -> list[tuple[str, ...]]:
    return [tuple(str(part) for part in err["loc"]) for err in response.json()["detail"]]


def test_path_parameter_must_be_positive(client: TestClient) -> None:
    response = client.get(f"{ITEMS}/0")
    assert response.status_code == 422
    assert _errors(response) == [("path", "item_id")]


def test_path_parameter_must_be_an_integer(client: TestClient) -> None:
    response = client.get(f"{ITEMS}/abc")
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "int_parsing"


def test_body_rejects_unknown_fields(client: TestClient, auth: dict[str, str]) -> None:
    response = client.post(ITEMS, json={"title": "x", "price": "1", "colour": "red"}, headers=auth)
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "extra_forbidden"


def test_price_must_be_positive_with_two_decimals(client: TestClient, auth: dict[str, str]) -> None:
    too_precise = client.post(ITEMS, json={"title": "x", "price": "1.001"}, headers=auth)
    negative = client.post(ITEMS, json={"title": "y", "price": "-1"}, headers=auth)
    assert too_precise.json()["detail"][0]["type"] == "decimal_max_places"
    assert negative.json()["detail"][0]["type"] == "greater_than"


def test_tag_pattern_is_enforced(client: TestClient, auth: dict[str, str]) -> None:
    response = client.post(ITEMS, json={"title": "x", "price": "1", "tags": ["no spaces"]}, headers=auth)
    assert response.status_code == 422
    assert _errors(response) == [("body", "tags", "0")]


def test_empty_patch_is_rejected(client: TestClient, auth: dict[str, str]) -> None:
    response = client.patch(f"{ITEMS}/1", json={}, headers=auth)
    assert response.status_code == 422
    assert "send at least one field" in response.json()["detail"][0]["msg"]


def test_query_parameter_length(client: TestClient) -> None:
    response = client.get(ITEMS, params={"q": "a"})
    assert response.status_code == 422
    assert _errors(response) == [("query", "q")]


def test_json_body_without_content_type_is_not_parsed(client: TestClient, auth: dict[str, str]) -> None:
    # strict_content_type (on by default) refuses to read JSON from a body
    # that has no Content-Type header, which blocks a class of CSRF tricks.
    response = client.post(
        ITEMS,
        content=b'{"title": "sneaky", "price": "1"}',
        headers={**auth, "Content-Type": ""},
    )
    assert response.status_code == 422
