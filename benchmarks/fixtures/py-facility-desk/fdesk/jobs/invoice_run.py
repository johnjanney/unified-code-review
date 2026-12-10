# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Weekly payment run: export approved invoices to the bank file and mark them paid."""
import csv
import io
import logging
from datetime import datetime, timezone

from sqlalchemy import select

from fdesk.core import mail
from fdesk.core.money import total
from fdesk.core.tasks import job
from fdesk.db import SessionLocal
from fdesk.domains.invoices.models import Invoice
from fdesk.domains.users.models import User
from fdesk.domains.vendors.models import Vendor

log = logging.getLogger("fdesk.jobs.invoice_run")


@job("invoice-payment-run", every_minutes=7 * 24 * 60)
def payment_run() -> None:
    now = datetime.now(timezone.utc)
    with SessionLocal() as db:
        approved = db.scalars(select(Invoice).where(Invoice.status == "approved").with_for_update()).all()
        by_org: dict[int, list[Invoice]] = {}
        for invoice in approved:
            by_org.setdefault(invoice.org_id, []).append(invoice)
        for org_id, items in by_org.items():
            out = io.StringIO()
            writer = csv.writer(out)
            writer.writerow(["invoice", "vendor", "tax_id", "amount", "currency"])
            for invoice in items:
                vendor = db.get(Vendor, invoice.vendor_id)
                writer.writerow([invoice.number, vendor.name, vendor.tax_id or "", str(invoice.amount), invoice.currency])
                invoice.status = "paid"
                invoice.paid_at = now
            admins = db.scalars(select(User.email).where(User.org_id == org_id, User.role == "admin", User.is_active.is_(True))).all()
            if admins:
                mail.send(list(admins), "Payment run", f"{len(items)} invoices, total {total([i.amount for i in items])}.",
                          attachments=[("payment-run.csv", out.getvalue().encode(), "text/csv")])
            log.info("payment run", extra={"fields": {"org_id": org_id, "count": len(items)}})
        db.commit()
