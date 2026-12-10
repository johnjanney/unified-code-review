# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.buildings.repository import buildings as buildings_repo
from fdesk.domains.users.models import User

from .models import Announcement
from .repository import announcements
from .schemas import AnnouncementCreate, AnnouncementUpdate


def create_announcement(db: Session, user: User, payload: AnnouncementCreate) -> Announcement:
    data = payload.model_dump()
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    data["author_id"] = user.id
    obj = announcements.create(db, user.org_id, data)
    audit.record(db, user, "create", "announcement", obj.id)
    return obj


def update_announcement(db: Session, user: User, item_id: int, payload: AnnouncementUpdate) -> Announcement:
    obj = announcements.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("announcement")
    data = payload.model_dump(exclude_unset=True)
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    apply_updates(obj, data)
    audit.record(db, user, "update", "announcement", obj.id, {"fields": sorted(data)})
    return obj


def delete_announcement(db: Session, user: User, item_id: int) -> None:
    obj = announcements.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("announcement")
    announcements.delete(db, obj)
    audit.record(db, user, "delete", "announcement", item_id)
