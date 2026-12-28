import pytest

FREE_TITLE = 1
PREMIUM_TITLE = 2


@pytest.mark.smoke
@pytest.mark.parametrize(
    ("plan", "title_id", "expected_status"),
    [
        ("free", FREE_TITLE, 200),
        ("free", PREMIUM_TITLE, 403),
        ("premium", FREE_TITLE, 200),
        ("premium", PREMIUM_TITLE, 200),
    ],
)
def test_plan_decides_who_can_play(client, auth_headers, plan, title_id, expected_status):
    response = client.get(f"/titles/{title_id}/playback", headers=auth_headers(plan))

    assert response.status_code == expected_status


def test_playback_requires_login(client):
    assert client.get(f"/titles/{FREE_TITLE}/playback").status_code == 401
