# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.assets.repository import assets as assets_repo
from fdesk.domains.users.models import User

from .models import Schedule
from .repository import schedules
from .schemas import ScheduleCreate, ScheduleUpdate


def create_schedule(db: Session, user: User, payload: ScheduleCreate) -> Schedule:
    data = payload.model_dump()
    if data.get("asset_id") is not None and assets_repo.get_for_org(db, user.org_id, data["asset_id"]) is None:
        raise NotFound("asset")
    obj = schedules.create(db, user.org_id, data)
    audit.record(db, user, "create", "schedule", obj.id)
    return obj


def update_schedule(db: Session, user: User, item_id: int, payload: ScheduleUpdate) -> Schedule:
    obj = schedules.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("schedule")
    data = payload.model_dump(exclude_unset=True)
    if data.get("asset_id") is not None and assets_repo.get_for_org(db, user.org_id, data["asset_id"]) is None:
        raise NotFound("asset")
    apply_updates(obj, data)
    audit.record(db, user, "update", "schedule", obj.id, {"fields": sorted(data)})
    return obj


def delete_schedule(db: Session, user: User, item_id: int) -> None:
    obj = schedules.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("schedule")
    schedules.delete(db, obj)
    audit.record(db, user, "delete", "schedule", item_id)
