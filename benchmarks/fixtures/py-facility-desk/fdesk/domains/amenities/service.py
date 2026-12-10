# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.buildings.repository import buildings as buildings_repo
from fdesk.domains.users.models import User

from .models import Amenity
from .repository import amenities
from .schemas import AmenityCreate, AmenityUpdate


def create_amenitie(db: Session, user: User, payload: AmenityCreate) -> Amenity:
    data = payload.model_dump()
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    obj = amenities.create(db, user.org_id, data)
    audit.record(db, user, "create", "amenitie", obj.id)
    return obj


def update_amenitie(db: Session, user: User, item_id: int, payload: AmenityUpdate) -> Amenity:
    obj = amenities.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("amenitie")
    data = payload.model_dump(exclude_unset=True)
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    apply_updates(obj, data)
    audit.record(db, user, "update", "amenitie", obj.id, {"fields": sorted(data)})
    return obj


def delete_amenitie(db: Session, user: User, item_id: int) -> None:
    obj = amenities.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("amenitie")
    amenities.delete(db, obj)
    audit.record(db, user, "delete", "amenitie", item_id)
