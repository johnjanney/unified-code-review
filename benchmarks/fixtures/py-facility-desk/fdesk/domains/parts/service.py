# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.users.models import User

from .models import Part
from .repository import parts
from .schemas import PartCreate, PartUpdate


def create_part(db: Session, user: User, payload: PartCreate) -> Part:
    data = payload.model_dump()
    obj = parts.create(db, user.org_id, data)
    audit.record(db, user, "create", "part", obj.id)
    return obj


def update_part(db: Session, user: User, item_id: int, payload: PartUpdate) -> Part:
    obj = parts.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("part")
    data = payload.model_dump(exclude_unset=True)
    apply_updates(obj, data)
    audit.record(db, user, "update", "part", obj.id, {"fields": sorted(data)})
    return obj


def delete_part(db: Session, user: User, item_id: int) -> None:
    obj = parts.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("part")
    parts.delete(db, obj)
    audit.record(db, user, "delete", "part", item_id)
