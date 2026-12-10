# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.tenants.repository import tenants as tenants_repo
from fdesk.domains.units.repository import units as units_repo
from fdesk.domains.users.models import User

from .models import Lease
from .repository import leases
from .schemas import LeaseCreate, LeaseUpdate


def create_lease(db: Session, user: User, payload: LeaseCreate) -> Lease:
    data = payload.model_dump()
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    if data.get("tenant_id") is not None and tenants_repo.get_for_org(db, user.org_id, data["tenant_id"]) is None:
        raise NotFound("tenant")
    data["status"] = "draft"
    obj = leases.create(db, user.org_id, data)
    audit.record(db, user, "create", "lease", obj.id)
    return obj


def update_lease(db: Session, user: User, item_id: int, payload: LeaseUpdate) -> Lease:
    obj = leases.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("lease")
    data = payload.model_dump(exclude_unset=True)
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    if data.get("tenant_id") is not None and tenants_repo.get_for_org(db, user.org_id, data["tenant_id"]) is None:
        raise NotFound("tenant")
    apply_updates(obj, data)
    audit.record(db, user, "update", "lease", obj.id, {"fields": sorted(data)})
    return obj


def delete_lease(db: Session, user: User, item_id: int) -> None:
    obj = leases.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("lease")
    leases.delete(db, obj)
    audit.record(db, user, "delete", "lease", item_id)
