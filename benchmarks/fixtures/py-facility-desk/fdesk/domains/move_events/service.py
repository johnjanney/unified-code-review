# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.tenants.repository import tenants as tenants_repo
from fdesk.domains.units.repository import units as units_repo
from fdesk.domains.users.models import User

from .models import MoveEvent
from .repository import move_events
from .schemas import MoveEventCreate, MoveEventUpdate


def create_move_event(db: Session, user: User, payload: MoveEventCreate) -> MoveEvent:
    data = payload.model_dump()
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    if data.get("tenant_id") is not None and tenants_repo.get_for_org(db, user.org_id, data["tenant_id"]) is None:
        raise NotFound("tenant")
    obj = move_events.create(db, user.org_id, data)
    audit.record(db, user, "create", "move_event", obj.id)
    return obj


def update_move_event(db: Session, user: User, item_id: int, payload: MoveEventUpdate) -> MoveEvent:
    obj = move_events.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("move event")
    data = payload.model_dump(exclude_unset=True)
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    if data.get("tenant_id") is not None and tenants_repo.get_for_org(db, user.org_id, data["tenant_id"]) is None:
        raise NotFound("tenant")
    apply_updates(obj, data)
    audit.record(db, user, "update", "move_event", obj.id, {"fields": sorted(data)})
    return obj


def delete_move_event(db: Session, user: User, item_id: int) -> None:
    obj = move_events.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("move event")
    move_events.delete(db, obj)
    audit.record(db, user, "delete", "move_event", item_id)
