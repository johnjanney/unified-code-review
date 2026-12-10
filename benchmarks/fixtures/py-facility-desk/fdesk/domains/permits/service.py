# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.buildings.repository import buildings as buildings_repo
from fdesk.domains.work_orders.repository import work_orders as work_orders_repo
from fdesk.domains.users.models import User

from .models import Permit
from .repository import permits
from .schemas import PermitCreate, PermitUpdate


def create_permit(db: Session, user: User, payload: PermitCreate) -> Permit:
    data = payload.model_dump()
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("work_order_id") is not None and work_orders_repo.get_for_org(db, user.org_id, data["work_order_id"]) is None:
        raise NotFound("work order")
    obj = permits.create(db, user.org_id, data)
    audit.record(db, user, "create", "permit", obj.id)
    return obj


def update_permit(db: Session, user: User, item_id: int, payload: PermitUpdate) -> Permit:
    obj = permits.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("permit")
    data = payload.model_dump(exclude_unset=True)
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("work_order_id") is not None and work_orders_repo.get_for_org(db, user.org_id, data["work_order_id"]) is None:
        raise NotFound("work order")
    apply_updates(obj, data)
    audit.record(db, user, "update", "permit", obj.id, {"fields": sorted(data)})
    return obj


def delete_permit(db: Session, user: User, item_id: int) -> None:
    obj = permits.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("permit")
    permits.delete(db, obj)
    audit.record(db, user, "delete", "permit", item_id)
