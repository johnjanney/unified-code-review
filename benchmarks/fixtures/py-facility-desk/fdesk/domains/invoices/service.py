# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import BadRequest, Conflict, NotFound
from fdesk.core.money import quantize
from fdesk.domains.users.models import User
from fdesk.domains.vendors.repository import vendors as vendors_repo
from fdesk.domains.work_orders.repository import work_orders as work_orders_repo

from .models import Invoice
from .repository import invoices
from .schemas import InvoiceCreate, InvoiceUpdate


def _get(db: Session, user: User, item_id: int) -> Invoice:
    obj = invoices.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("invoice")
    return obj


def create_invoice(db: Session, user: User, payload: InvoiceCreate) -> Invoice:
    data = payload.model_dump()
    if vendors_repo.get_for_org(db, user.org_id, data["vendor_id"]) is None:
        raise NotFound("vendor")
    if work_orders_repo.get_for_org(db, user.org_id, data["work_order_id"]) is None:
        raise NotFound("work order")
    data["amount"] = quantize(data["amount"])
    data.update(status="draft", submitted_by=user.id, approved_by=None, approved_at=None, paid_at=None)
    obj = invoices.create(db, user.org_id, data)
    audit.record(db, user, "create", "invoice", obj.id)
    return obj


def update_invoice(db: Session, user: User, item_id: int, payload: InvoiceUpdate) -> Invoice:
    obj = _get(db, user, item_id)
    if obj.status == "paid":
        raise Conflict("Paid invoices cannot be changed")
    data = payload.model_dump(exclude_unset=True)
    if "vendor_id" in data and vendors_repo.get_for_org(db, user.org_id, data["vendor_id"]) is None:
        raise NotFound("vendor")
    if "work_order_id" in data and work_orders_repo.get_for_org(db, user.org_id, data["work_order_id"]) is None:
        raise NotFound("work order")
    if "amount" in data:
        data["amount"] = quantize(data["amount"])
    apply_updates(obj, data)
    audit.record(db, user, "update", "invoice", obj.id, {"fields": sorted(data)})
    return obj


def submit_invoice(db: Session, user: User, item_id: int) -> Invoice:
    obj = _get(db, user, item_id)
    if obj.status not in ("draft", "rejected"):
        raise Conflict(f"Cannot submit an invoice that is {obj.status}")
    obj.status = "submitted"
    audit.record(db, user, "submit", "invoice", obj.id)
    return obj


def approve_invoice(db: Session, user: User, item_id: int) -> Invoice:
    obj = _get(db, user, item_id)
    if obj.status != "submitted":
        raise Conflict(f"Cannot approve an invoice that is {obj.status}")
    if obj.submitted_by == user.id:
        raise Conflict("You cannot approve an invoice you submitted")
    if obj.amount > user.approval_limit:
        raise Conflict("The amount is above your approval limit")
    obj.status = "approved"
    obj.approved_by = user.id
    obj.approved_at = datetime.now(timezone.utc)
    audit.record(db, user, "approve", "invoice", obj.id, {"amount": str(obj.amount)})
    return obj


def reject_invoice(db: Session, user: User, item_id: int, reason: str) -> Invoice:
    obj = _get(db, user, item_id)
    if obj.status != "submitted":
        raise Conflict(f"Cannot reject an invoice that is {obj.status}")
    if not reason.strip():
        raise BadRequest("Give a reason")
    obj.status = "rejected"
    obj.notes = ((obj.notes or "") + f"\nRejected: {reason.strip()}")[:5000]
    audit.record(db, user, "reject", "invoice", obj.id)
    return obj


def delete_invoice(db: Session, user: User, item_id: int) -> None:
    obj = _get(db, user, item_id)
    if obj.status != "draft":
        raise Conflict("Only draft invoices can be deleted")
    invoices.delete(db, obj)
    audit.record(db, user, "delete", "invoice", item_id)
