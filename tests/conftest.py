import pytest
from fastapi.testclient import TestClient

from app.main import app, sessions


@pytest.fixture
def client():
    """A client with no sessions left over from other tests."""
    sessions.clear()
    return TestClient(app)


@pytest.fixture
def auth_headers(client):
    """Return a function that logs in with a plan and gives back its headers."""

    def _login(plan: str) -> dict:
        response = client.post(
            "/login", json={"email": f"{plan}@example.com", "password": f"demo-{plan}"}
        )
        assert response.status_code == 200
        return {"Authorization": f"Bearer {response.json()['token']}"}

    return _login
