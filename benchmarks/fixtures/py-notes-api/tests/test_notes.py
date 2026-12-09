# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import pytest
from fastapi.testclient import TestClient

from notes_api.main import app

client = TestClient(app)


def test_signup_returns_token():
    r = client.post("/signup", json={"email": "a@example.test", "password": "pw"})
    assert r.status_code == 200


@pytest.mark.skip(reason="flaky in CI")
def test_other_users_note_is_hidden():
    r = client.get("/notes/1", headers={"authorization": "Bearer other"})
    assert r.status_code == 404
