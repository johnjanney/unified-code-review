# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.buildings.repository import buildings as buildings_repo
from fdesk.domains.users.repository import users as users_repo
from fdesk.domains.users.models import User

from .models import Inspection
from .repository import inspections
from .schemas import InspectionCreate, InspectionUpdate


def create_inspection(db: Session, user: User, payload: InspectionCreate) -> Inspection:
    data = payload.model_dump()
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("inspector_id") is not None and users_repo.get_for_org(db, user.org_id, data["inspector_id"]) is None:
        raise NotFound("user")
    data["status"] = "scheduled"
    obj = inspections.create(db, user.org_id, data)
    audit.record(db, user, "create", "inspection", obj.id)
    return obj


def update_inspection(db: Session, user: User, item_id: int, payload: InspectionUpdate) -> Inspection:
    obj = inspections.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("inspection")
    data = payload.model_dump(exclude_unset=True)
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("inspector_id") is not None and users_repo.get_for_org(db, user.org_id, data["inspector_id"]) is None:
        raise NotFound("user")
    apply_updates(obj, data)
    audit.record(db, user, "update", "inspection", obj.id, {"fields": sorted(data)})
    return obj


def delete_inspection(db: Session, user: User, item_id: int) -> None:
    obj = inspections.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("inspection")
    inspections.delete(db, obj)
    audit.record(db, user, "delete", "inspection", item_id)
