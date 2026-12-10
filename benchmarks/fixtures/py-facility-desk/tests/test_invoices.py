# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""API tests for /invoices."""


def test_list_requires_sign_in(client):
    assert client.get("/invoices").status_code == 401


def test_list_is_scoped_to_the_organization(client, auth_headers, other_org_headers, fixtures):
    mine = client.get("/invoices", headers=auth_headers("admin")).json()["items"]
    theirs = client.get("/invoices", headers=other_org_headers).json()["items"]
    assert not {x["id"] for x in mine} & {x["id"] for x in theirs}


def test_create_and_read_back(client, auth_headers, fixtures):
    payload = {"vendor_id": fixtures.get("vendors", 1), "work_order_id": fixtures.get("work_orders", 1), "number": "Sample", "amount": "120.50", "currency": 'USD'}
    created = client.post("/invoices", json=payload, headers=auth_headers("admin"))
    assert created.status_code == 201, created.text
    fetched = client.get(f"/invoices/{created.json()['id']}", headers=auth_headers("admin"))
    assert fetched.status_code == 200


def test_other_organization_cannot_read(client, auth_headers, other_org_headers, fixtures):
    payload = {"vendor_id": fixtures.get("vendors", 1), "work_order_id": fixtures.get("work_orders", 1), "number": "Sample", "amount": "120.50", "currency": 'USD'}
    created = client.post("/invoices", json=payload, headers=auth_headers("admin")).json()
    assert client.get(f"/invoices/{created['id']}", headers=other_org_headers).status_code == 404


def test_viewer_cannot_create(client, auth_headers, fixtures):
    assert client.post("/invoices", json={}, headers=auth_headers("viewer")).status_code == 403
