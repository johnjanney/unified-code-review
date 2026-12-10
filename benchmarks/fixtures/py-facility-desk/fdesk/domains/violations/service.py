# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.units.repository import units as units_repo
from fdesk.domains.users.models import User

from .models import Violation
from .repository import violations
from .schemas import ViolationCreate, ViolationUpdate


def create_violation(db: Session, user: User, payload: ViolationCreate) -> Violation:
    data = payload.model_dump()
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    obj = violations.create(db, user.org_id, data)
    audit.record(db, user, "create", "violation", obj.id)
    return obj


def update_violation(db: Session, user: User, item_id: int, payload: ViolationUpdate) -> Violation:
    obj = violations.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("violation")
    data = payload.model_dump(exclude_unset=True)
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    apply_updates(obj, data)
    audit.record(db, user, "update", "violation", obj.id, {"fields": sorted(data)})
    return obj


def delete_violation(db: Session, user: User, item_id: int) -> None:
    obj = violations.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("violation")
    violations.delete(db, obj)
    audit.record(db, user, "delete", "violation", item_id)
