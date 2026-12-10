# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""API tests for /audit-log."""


def test_list_requires_sign_in(client):
    assert client.get("/audit-log").status_code == 401


def test_list_is_scoped_to_the_organization(client, auth_headers, other_org_headers, fixtures):
    mine = client.get("/audit-log", headers=auth_headers("admin")).json()["items"]
    theirs = client.get("/audit-log", headers=other_org_headers).json()["items"]
    assert not {x["id"] for x in mine} & {x["id"] for x in theirs}
