# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Invoice submission and approval."""


def _invoice(client, headers, fixtures, amount="250.00"):
    return client.post("/invoices", json={"vendor_id": fixtures["vendors"], "work_order_id": fixtures["work_orders"],
                                          "number": "INV-1", "amount": amount, "currency": "USD"}, headers=headers).json()


def test_submitter_cannot_approve_own_invoice(client, auth_headers, fixtures):
    inv = _invoice(client, auth_headers("manager"), fixtures)
    client.post(f"/invoices/{inv['id']}/submit", headers=auth_headers("manager"))
    assert client.post(f"/invoices/{inv['id']}/approve", headers=auth_headers("manager")).status_code == 409


def test_approval_limit(client, auth_headers, fixtures):
    inv = _invoice(client, auth_headers("technician"), fixtures, amount="5000.00")
    client.post(f"/invoices/{inv['id']}/submit", headers=auth_headers("technician"))
    assert client.post(f"/invoices/{inv['id']}/approve", headers=auth_headers("manager")).status_code == 409


def test_paid_invoice_is_locked(client, auth_headers, fixtures, db):
    from fdesk.domains.invoices.models import Invoice

    inv = _invoice(client, auth_headers("technician"), fixtures)
    db.get(Invoice, inv["id"]).status = "paid"
    db.commit()
    assert client.patch(f"/invoices/{inv['id']}", json={"amount": "1.00"}, headers=auth_headers("technician")).status_code == 409
