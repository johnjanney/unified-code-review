# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""API tests for /leases."""


def test_list_requires_sign_in(client):
    assert client.get("/leases").status_code == 401


def test_list_is_scoped_to_the_organization(client, auth_headers, other_org_headers, fixtures):
    mine = client.get("/leases", headers=auth_headers("admin")).json()["items"]
    theirs = client.get("/leases", headers=other_org_headers).json()["items"]
    assert not {x["id"] for x in mine} & {x["id"] for x in theirs}


def test_create_and_read_back(client, auth_headers, fixtures):
    payload = {"unit_id": fixtures.get("units", 1), "tenant_id": fixtures.get("tenants", 1), "starts_on": "2026-03-01", "monthly_rent": "120.50", "deposit": "120.50", "notice_days": 3}
    created = client.post("/leases", json=payload, headers=auth_headers("admin"))
    assert created.status_code == 201, created.text
    fetched = client.get(f"/leases/{created.json()['id']}", headers=auth_headers("admin"))
    assert fetched.status_code == 200


def test_other_organization_cannot_read(client, auth_headers, other_org_headers, fixtures):
    payload = {"unit_id": fixtures.get("units", 1), "tenant_id": fixtures.get("tenants", 1), "starts_on": "2026-03-01", "monthly_rent": "120.50", "deposit": "120.50", "notice_days": 3}
    created = client.post("/leases", json=payload, headers=auth_headers("admin")).json()
    assert client.get(f"/leases/{created['id']}", headers=other_org_headers).status_code == 404


def test_viewer_cannot_create(client, auth_headers, fixtures):
    assert client.post("/leases", json={}, headers=auth_headers("viewer")).status_code == 403
