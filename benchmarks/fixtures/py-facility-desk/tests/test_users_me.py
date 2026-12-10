# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""The signed-in user's own profile."""


def test_read_me(client, auth_headers):
    assert client.get("/users/me", headers=auth_headers("viewer")).json()["role"] == "viewer"


def test_update_my_name(client, auth_headers):
    response = client.patch("/users/me", json={"name": "New Name"}, headers=auth_headers("viewer"))
    assert response.status_code == 200
    assert response.json()["name"] == "New Name"


def test_only_admins_change_roles(client, auth_headers, org):
    _, people = org
    response = client.patch(f"/users/{people['viewer'].id}", json={"role": "admin"}, headers=auth_headers("manager"))
    assert response.status_code == 403
