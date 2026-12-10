# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.buildings.repository import buildings as buildings_repo
from fdesk.domains.units.repository import units as units_repo
from fdesk.domains.users.models import User

from .models import ParkingSpace
from .repository import parking
from .schemas import ParkingSpaceCreate, ParkingSpaceUpdate


def create_parking_space(db: Session, user: User, payload: ParkingSpaceCreate) -> ParkingSpace:
    data = payload.model_dump()
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("assigned_unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["assigned_unit_id"]) is None:
        raise NotFound("unit")
    obj = parking.create(db, user.org_id, data)
    audit.record(db, user, "create", "parking_space", obj.id)
    return obj


def update_parking_space(db: Session, user: User, item_id: int, payload: ParkingSpaceUpdate) -> ParkingSpace:
    obj = parking.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("parking space")
    data = payload.model_dump(exclude_unset=True)
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("assigned_unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["assigned_unit_id"]) is None:
        raise NotFound("unit")
    apply_updates(obj, data)
    audit.record(db, user, "update", "parking_space", obj.id, {"fields": sorted(data)})
    return obj


def delete_parking_space(db: Session, user: User, item_id: int) -> None:
    obj = parking.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("parking space")
    parking.delete(db, obj)
    audit.record(db, user, "delete", "parking_space", item_id)
