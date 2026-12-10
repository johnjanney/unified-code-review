# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.vendors.repository import vendors as vendors_repo
from fdesk.domains.work_orders.repository import work_orders as work_orders_repo
from fdesk.domains.users.models import User

from .models import PurchaseOrder
from .repository import purchase_orders
from .schemas import PurchaseOrderCreate, PurchaseOrderUpdate


def create_purchase_order(db: Session, user: User, payload: PurchaseOrderCreate) -> PurchaseOrder:
    data = payload.model_dump()
    if data.get("vendor_id") is not None and vendors_repo.get_for_org(db, user.org_id, data["vendor_id"]) is None:
        raise NotFound("vendor")
    if data.get("work_order_id") is not None and work_orders_repo.get_for_org(db, user.org_id, data["work_order_id"]) is None:
        raise NotFound("work order")
    data["status"] = "draft"
    data["issued_by"] = user.id
    obj = purchase_orders.create(db, user.org_id, data)
    audit.record(db, user, "create", "purchase_order", obj.id)
    return obj


def update_purchase_order(db: Session, user: User, item_id: int, payload: PurchaseOrderUpdate) -> PurchaseOrder:
    obj = purchase_orders.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("purchase order")
    data = payload.model_dump(exclude_unset=True)
    if data.get("vendor_id") is not None and vendors_repo.get_for_org(db, user.org_id, data["vendor_id"]) is None:
        raise NotFound("vendor")
    if data.get("work_order_id") is not None and work_orders_repo.get_for_org(db, user.org_id, data["work_order_id"]) is None:
        raise NotFound("work order")
    apply_updates(obj, data)
    audit.record(db, user, "update", "purchase_order", obj.id, {"fields": sorted(data)})
    return obj


def delete_purchase_order(db: Session, user: User, item_id: int) -> None:
    obj = purchase_orders.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("purchase order")
    purchase_orders.delete(db, obj)
    audit.record(db, user, "delete", "purchase_order", item_id)
