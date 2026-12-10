# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.parking.repository import parking as parking_repo
from fdesk.domains.units.repository import units as units_repo
from fdesk.domains.users.models import User

from .models import Vehicle
from .repository import vehicles
from .schemas import VehicleCreate, VehicleUpdate


def create_vehicle(db: Session, user: User, payload: VehicleCreate) -> Vehicle:
    data = payload.model_dump()
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    if data.get("parking_space_id") is not None and parking_repo.get_for_org(db, user.org_id, data["parking_space_id"]) is None:
        raise NotFound("parking space")
    obj = vehicles.create(db, user.org_id, data)
    audit.record(db, user, "create", "vehicle", obj.id)
    return obj


def update_vehicle(db: Session, user: User, item_id: int, payload: VehicleUpdate) -> Vehicle:
    obj = vehicles.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("vehicle")
    data = payload.model_dump(exclude_unset=True)
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    if data.get("parking_space_id") is not None and parking_repo.get_for_org(db, user.org_id, data["parking_space_id"]) is None:
        raise NotFound("parking space")
    apply_updates(obj, data)
    audit.record(db, user, "update", "vehicle", obj.id, {"fields": sorted(data)})
    return obj


def delete_vehicle(db: Session, user: User, item_id: int) -> None:
    obj = vehicles.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("vehicle")
    vehicles.delete(db, obj)
    audit.record(db, user, "delete", "vehicle", item_id)
