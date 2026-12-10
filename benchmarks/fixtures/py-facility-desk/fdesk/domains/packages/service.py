# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.buildings.repository import buildings as buildings_repo
from fdesk.domains.units.repository import units as units_repo
from fdesk.domains.users.models import User

from .models import Package
from .repository import packages
from .schemas import PackageCreate, PackageUpdate


def create_package(db: Session, user: User, payload: PackageCreate) -> Package:
    data = payload.model_dump()
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    obj = packages.create(db, user.org_id, data)
    audit.record(db, user, "create", "package", obj.id)
    return obj


def update_package(db: Session, user: User, item_id: int, payload: PackageUpdate) -> Package:
    obj = packages.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("package")
    data = payload.model_dump(exclude_unset=True)
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    apply_updates(obj, data)
    audit.record(db, user, "update", "package", obj.id, {"fields": sorted(data)})
    return obj


def delete_package(db: Session, user: User, item_id: int) -> None:
    obj = packages.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("package")
    packages.delete(db, obj)
    audit.record(db, user, "delete", "package", item_id)
