# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.units.repository import units as units_repo
from fdesk.domains.users.models import User

from .models import KeyRecord
from .repository import keys
from .schemas import KeyRecordCreate, KeyRecordUpdate


def create_key_record(db: Session, user: User, payload: KeyRecordCreate) -> KeyRecord:
    data = payload.model_dump()
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    obj = keys.create(db, user.org_id, data)
    audit.record(db, user, "create", "key_record", obj.id)
    return obj


def update_key_record(db: Session, user: User, item_id: int, payload: KeyRecordUpdate) -> KeyRecord:
    obj = keys.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("key record")
    data = payload.model_dump(exclude_unset=True)
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    apply_updates(obj, data)
    audit.record(db, user, "update", "key_record", obj.id, {"fields": sorted(data)})
    return obj


def delete_key_record(db: Session, user: User, item_id: int) -> None:
    obj = keys.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("key record")
    keys.delete(db, obj)
    audit.record(db, user, "delete", "key_record", item_id)
