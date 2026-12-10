# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""API tests for /announcements."""


def test_list_requires_sign_in(client):
    assert client.get("/announcements").status_code == 401


def test_list_is_scoped_to_the_organization(client, auth_headers, other_org_headers, fixtures):
    mine = client.get("/announcements", headers=auth_headers("admin")).json()["items"]
    theirs = client.get("/announcements", headers=other_org_headers).json()["items"]
    assert not {x["id"] for x in mine} & {x["id"] for x in theirs}


def test_create_and_read_back(client, auth_headers, fixtures):
    payload = {"title": "Sample", "body": "Details", "publish_on": "2026-03-01"}
    created = client.post("/announcements", json=payload, headers=auth_headers("admin"))
    assert created.status_code == 201, created.text
    fetched = client.get(f"/announcements/{created.json()['id']}", headers=auth_headers("admin"))
    assert fetched.status_code == 200


def test_other_organization_cannot_read(client, auth_headers, other_org_headers, fixtures):
    payload = {"title": "Sample", "body": "Details", "publish_on": "2026-03-01"}
    created = client.post("/announcements", json=payload, headers=auth_headers("admin")).json()
    assert client.get(f"/announcements/{created['id']}", headers=other_org_headers).status_code == 404


def test_viewer_cannot_create(client, auth_headers, fixtures):
    assert client.post("/announcements", json={}, headers=auth_headers("viewer")).status_code == 403
