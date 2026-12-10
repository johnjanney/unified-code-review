# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.units.repository import units as units_repo
from fdesk.domains.users.models import User

from .models import MeterReading
from .repository import meters
from .schemas import MeterReadingCreate, MeterReadingUpdate


def create_meter_reading(db: Session, user: User, payload: MeterReadingCreate) -> MeterReading:
    data = payload.model_dump()
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    data["read_by"] = user.id
    obj = meters.create(db, user.org_id, data)
    audit.record(db, user, "create", "meter_reading", obj.id)
    return obj


def update_meter_reading(db: Session, user: User, item_id: int, payload: MeterReadingUpdate) -> MeterReading:
    obj = meters.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("meter reading")
    data = payload.model_dump(exclude_unset=True)
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    apply_updates(obj, data)
    audit.record(db, user, "update", "meter_reading", obj.id, {"fields": sorted(data)})
    return obj


def delete_meter_reading(db: Session, user: User, item_id: int) -> None:
    obj = meters.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("meter reading")
    meters.delete(db, obj)
    audit.record(db, user, "delete", "meter_reading", item_id)
