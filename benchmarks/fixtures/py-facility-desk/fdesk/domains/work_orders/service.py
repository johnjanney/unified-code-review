# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.assets.repository import assets as assets_repo
from fdesk.domains.buildings.repository import buildings as buildings_repo
from fdesk.domains.units.repository import units as units_repo
from fdesk.domains.users.repository import users as users_repo
from fdesk.domains.vendors.repository import vendors as vendors_repo
from fdesk.domains.users.models import User

from .models import WorkOrder
from .repository import work_orders
from .schemas import WorkOrderCreate, WorkOrderUpdate


def create_work_order(db: Session, user: User, payload: WorkOrderCreate) -> WorkOrder:
    data = payload.model_dump()
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    if data.get("asset_id") is not None and assets_repo.get_for_org(db, user.org_id, data["asset_id"]) is None:
        raise NotFound("asset")
    if data.get("assignee_id") is not None and users_repo.get_for_org(db, user.org_id, data["assignee_id"]) is None:
        raise NotFound("user")
    if data.get("vendor_id") is not None and vendors_repo.get_for_org(db, user.org_id, data["vendor_id"]) is None:
        raise NotFound("vendor")
    data["status"] = "open"
    data["reported_by"] = user.id
    data["closed_at"] = None
    obj = work_orders.create(db, user.org_id, data)
    audit.record(db, user, "create", "work_order", obj.id)
    return obj


def update_work_order(db: Session, user: User, item_id: int, payload: WorkOrderUpdate) -> WorkOrder:
    obj = work_orders.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("work order")
    data = payload.model_dump(exclude_unset=True)
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    if data.get("asset_id") is not None and assets_repo.get_for_org(db, user.org_id, data["asset_id"]) is None:
        raise NotFound("asset")
    if data.get("assignee_id") is not None and users_repo.get_for_org(db, user.org_id, data["assignee_id"]) is None:
        raise NotFound("user")
    if data.get("vendor_id") is not None and vendors_repo.get_for_org(db, user.org_id, data["vendor_id"]) is None:
        raise NotFound("vendor")
    apply_updates(obj, data)
    audit.record(db, user, "update", "work_order", obj.id, {"fields": sorted(data)})
    return obj


def delete_work_order(db: Session, user: User, item_id: int) -> None:
    obj = work_orders.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("work order")
    work_orders.delete(db, obj)
    audit.record(db, user, "delete", "work_order", item_id)
