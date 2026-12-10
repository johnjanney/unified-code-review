# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.buildings.repository import buildings as buildings_repo
from fdesk.domains.units.repository import units as units_repo
from fdesk.domains.users.models import User

from .models import Visitor
from .repository import visitors
from .schemas import VisitorCreate, VisitorUpdate


def create_visitor(db: Session, user: User, payload: VisitorCreate) -> Visitor:
    data = payload.model_dump()
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    obj = visitors.create(db, user.org_id, data)
    audit.record(db, user, "create", "visitor", obj.id)
    return obj


def update_visitor(db: Session, user: User, item_id: int, payload: VisitorUpdate) -> Visitor:
    obj = visitors.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("visitor")
    data = payload.model_dump(exclude_unset=True)
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    apply_updates(obj, data)
    audit.record(db, user, "update", "visitor", obj.id, {"fields": sorted(data)})
    return obj


def delete_visitor(db: Session, user: User, item_id: int) -> None:
    obj = visitors.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("visitor")
    visitors.delete(db, obj)
    audit.record(db, user, "delete", "visitor", item_id)
