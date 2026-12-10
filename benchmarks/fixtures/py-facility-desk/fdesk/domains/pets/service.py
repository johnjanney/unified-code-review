# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.units.repository import units as units_repo
from fdesk.domains.users.models import User

from .models import Pet
from .repository import pets
from .schemas import PetCreate, PetUpdate


def create_pet(db: Session, user: User, payload: PetCreate) -> Pet:
    data = payload.model_dump()
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    obj = pets.create(db, user.org_id, data)
    audit.record(db, user, "create", "pet", obj.id)
    return obj


def update_pet(db: Session, user: User, item_id: int, payload: PetUpdate) -> Pet:
    obj = pets.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("pet")
    data = payload.model_dump(exclude_unset=True)
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    apply_updates(obj, data)
    audit.record(db, user, "update", "pet", obj.id, {"fields": sorted(data)})
    return obj


def delete_pet(db: Session, user: User, item_id: int) -> None:
    obj = pets.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("pet")
    pets.delete(db, obj)
    audit.record(db, user, "delete", "pet", item_id)
