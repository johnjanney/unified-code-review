# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Report previews."""


def test_preview_rejects_unknown_sort(client, auth_headers):
    response = client.get("/reports/preview", params={"entity": "invoices", "sort": "password_hash"}, headers=auth_headers("manager"))
    assert response.status_code == 400


def test_preview_sorts_descending(client, auth_headers, fixtures):
    response = client.get("/reports/preview", params={"entity": "work_orders", "sort": "-created_at"}, headers=auth_headers("manager"))
    assert response.status_code == 200
