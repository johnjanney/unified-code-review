# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.buildings.repository import buildings as buildings_repo
from fdesk.domains.users.models import User

from .models import Unit
from .repository import units
from .schemas import UnitCreate, UnitUpdate


def create_unit(db: Session, user: User, payload: UnitCreate) -> Unit:
    data = payload.model_dump()
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    obj = units.create(db, user.org_id, data)
    audit.record(db, user, "create", "unit", obj.id)
    return obj


def update_unit(db: Session, user: User, item_id: int, payload: UnitUpdate) -> Unit:
    obj = units.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("unit")
    data = payload.model_dump(exclude_unset=True)
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    apply_updates(obj, data)
    audit.record(db, user, "update", "unit", obj.id, {"fields": sorted(data)})
    return obj


def delete_unit(db: Session, user: User, item_id: int) -> None:
    obj = units.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("unit")
    units.delete(db, obj)
    audit.record(db, user, "delete", "unit", item_id)
