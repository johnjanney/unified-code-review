# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Sign-in and password reset."""


def test_login_with_wrong_password_is_rejected(client, org):
    assert client.post("/auth/login", json={"email": "admin@x.test", "password": "nope"}).status_code == 401


def test_reset_request_does_not_reveal_accounts(client):
    response = client.post("/auth/reset", json={"email": "nobody@example.test"})
    assert response.status_code == 202


def test_reset_confirm_rejects_unknown_token(client):
    response = client.post("/auth/reset/confirm", json={"token": "0" * 40, "new_password": "a long new password"})
    assert response.status_code == 400
