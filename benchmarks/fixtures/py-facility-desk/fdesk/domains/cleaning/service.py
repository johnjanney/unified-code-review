# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.buildings.repository import buildings as buildings_repo
from fdesk.domains.vendors.repository import vendors as vendors_repo
from fdesk.domains.users.models import User

from .models import CleaningTask
from .repository import cleaning
from .schemas import CleaningTaskCreate, CleaningTaskUpdate


def create_cleaning_task(db: Session, user: User, payload: CleaningTaskCreate) -> CleaningTask:
    data = payload.model_dump()
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("vendor_id") is not None and vendors_repo.get_for_org(db, user.org_id, data["vendor_id"]) is None:
        raise NotFound("vendor")
    obj = cleaning.create(db, user.org_id, data)
    audit.record(db, user, "create", "cleaning_task", obj.id)
    return obj


def update_cleaning_task(db: Session, user: User, item_id: int, payload: CleaningTaskUpdate) -> CleaningTask:
    obj = cleaning.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("cleaning task")
    data = payload.model_dump(exclude_unset=True)
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("vendor_id") is not None and vendors_repo.get_for_org(db, user.org_id, data["vendor_id"]) is None:
        raise NotFound("vendor")
    apply_updates(obj, data)
    audit.record(db, user, "update", "cleaning_task", obj.id, {"fields": sorted(data)})
    return obj


def delete_cleaning_task(db: Session, user: User, item_id: int) -> None:
    obj = cleaning.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("cleaning task")
    cleaning.delete(db, obj)
    audit.record(db, user, "delete", "cleaning_task", item_id)
