import pytest


@pytest.mark.smoke
def test_service_is_healthy(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_search_ignores_upper_and_lower_case(client):
    body = client.get("/catalog", params={"search": "MAR"}).json()

    assert [item["name"] for item in body["items"]] == ["Mar Abierto", "Mar de Fondo"]


def test_search_without_matches_returns_an_empty_list(client):
    body = client.get("/catalog", params={"search": "zzz"}).json()

    assert body == {"total": 0, "items": []}
