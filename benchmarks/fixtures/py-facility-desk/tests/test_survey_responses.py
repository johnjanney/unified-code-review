# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""API tests for /survey-responses."""


def test_list_requires_sign_in(client):
    assert client.get("/survey-responses").status_code == 401


def test_list_is_scoped_to_the_organization(client, auth_headers, other_org_headers, fixtures):
    mine = client.get("/survey-responses", headers=auth_headers("admin")).json()["items"]
    theirs = client.get("/survey-responses", headers=other_org_headers).json()["items"]
    assert not {x["id"] for x in mine} & {x["id"] for x in theirs}


def test_create_and_read_back(client, auth_headers, fixtures):
    payload = {"survey_id": fixtures.get("surveys_tbl", 1), "answers": []}
    created = client.post("/survey-responses", json=payload, headers=auth_headers("admin"))
    assert created.status_code == 201, created.text
    fetched = client.get(f"/survey-responses/{created.json()['id']}", headers=auth_headers("admin"))
    assert fetched.status_code == 200


def test_other_organization_cannot_read(client, auth_headers, other_org_headers, fixtures):
    payload = {"survey_id": fixtures.get("surveys_tbl", 1), "answers": []}
    created = client.post("/survey-responses", json=payload, headers=auth_headers("admin")).json()
    assert client.get(f"/survey-responses/{created['id']}", headers=other_org_headers).status_code == 404


def test_viewer_cannot_create(client, auth_headers, fixtures):
    assert client.post("/survey-responses", json={}, headers=auth_headers("viewer")).status_code == 403
