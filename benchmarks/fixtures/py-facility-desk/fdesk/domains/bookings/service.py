# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.amenities.repository import amenities as amenities_repo
from fdesk.domains.units.repository import units as units_repo
from fdesk.domains.users.models import User

from .models import Booking
from .repository import bookings
from .schemas import BookingCreate, BookingUpdate


def create_booking(db: Session, user: User, payload: BookingCreate) -> Booking:
    data = payload.model_dump()
    if data.get("amenity_id") is not None and amenities_repo.get_for_org(db, user.org_id, data["amenity_id"]) is None:
        raise NotFound("amenitie")
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    obj = bookings.create(db, user.org_id, data)
    audit.record(db, user, "create", "booking", obj.id)
    return obj


def update_booking(db: Session, user: User, item_id: int, payload: BookingUpdate) -> Booking:
    obj = bookings.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("booking")
    data = payload.model_dump(exclude_unset=True)
    if data.get("amenity_id") is not None and amenities_repo.get_for_org(db, user.org_id, data["amenity_id"]) is None:
        raise NotFound("amenitie")
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    apply_updates(obj, data)
    audit.record(db, user, "update", "booking", obj.id, {"fields": sorted(data)})
    return obj


def delete_booking(db: Session, user: User, item_id: int) -> None:
    obj = bookings.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("booking")
    bookings.delete(db, obj)
    audit.record(db, user, "delete", "booking", item_id)
