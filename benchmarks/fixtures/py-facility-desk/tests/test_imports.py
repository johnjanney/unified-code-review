# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""API tests for /imports."""


def test_list_requires_sign_in(client):
    assert client.get("/imports").status_code == 401


def test_list_is_scoped_to_the_organization(client, auth_headers, other_org_headers, fixtures):
    mine = client.get("/imports", headers=auth_headers("admin")).json()["items"]
    theirs = client.get("/imports", headers=other_org_headers).json()["items"]
    assert not {x["id"] for x in mine} & {x["id"] for x in theirs}
