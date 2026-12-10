# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.users.repository import users as users_repo
from fdesk.domains.users.models import User

from .models import Building
from .repository import buildings
from .schemas import BuildingCreate, BuildingUpdate


def create_building(db: Session, user: User, payload: BuildingCreate) -> Building:
    data = payload.model_dump()
    if data.get("manager_id") is not None and users_repo.get_for_org(db, user.org_id, data["manager_id"]) is None:
        raise NotFound("user")
    obj = buildings.create(db, user.org_id, data)
    audit.record(db, user, "create", "building", obj.id)
    return obj


def update_building(db: Session, user: User, item_id: int, payload: BuildingUpdate) -> Building:
    obj = buildings.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("building")
    data = payload.model_dump(exclude_unset=True)
    if data.get("manager_id") is not None and users_repo.get_for_org(db, user.org_id, data["manager_id"]) is None:
        raise NotFound("user")
    apply_updates(obj, data)
    audit.record(db, user, "update", "building", obj.id, {"fields": sorted(data)})
    return obj


def delete_building(db: Session, user: User, item_id: int) -> None:
    obj = buildings.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("building")
    buildings.delete(db, obj)
    audit.record(db, user, "delete", "building", item_id)
