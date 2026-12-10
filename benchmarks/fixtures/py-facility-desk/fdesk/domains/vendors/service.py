# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.users.models import User

from .models import Vendor
from .repository import vendors
from .schemas import VendorCreate, VendorUpdate


def create_vendor(db: Session, user: User, payload: VendorCreate) -> Vendor:
    data = payload.model_dump()
    obj = vendors.create(db, user.org_id, data)
    audit.record(db, user, "create", "vendor", obj.id)
    return obj


def update_vendor(db: Session, user: User, item_id: int, payload: VendorUpdate) -> Vendor:
    obj = vendors.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("vendor")
    data = payload.model_dump(exclude_unset=True)
    apply_updates(obj, data)
    audit.record(db, user, "update", "vendor", obj.id, {"fields": sorted(data)})
    return obj


def delete_vendor(db: Session, user: User, item_id: int) -> None:
    obj = vendors.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("vendor")
    vendors.delete(db, obj)
    audit.record(db, user, "delete", "vendor", item_id)
