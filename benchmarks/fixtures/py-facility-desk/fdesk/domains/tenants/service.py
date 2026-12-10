# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.units.repository import units as units_repo
from fdesk.domains.users.models import User

from .models import Tenant
from .repository import tenants
from .schemas import TenantCreate, TenantUpdate


def create_tenant(db: Session, user: User, payload: TenantCreate) -> Tenant:
    data = payload.model_dump()
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    obj = tenants.create(db, user.org_id, data)
    audit.record(db, user, "create", "tenant", obj.id)
    return obj


def update_tenant(db: Session, user: User, item_id: int, payload: TenantUpdate) -> Tenant:
    obj = tenants.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("tenant")
    data = payload.model_dump(exclude_unset=True)
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    apply_updates(obj, data)
    audit.record(db, user, "update", "tenant", obj.id, {"fields": sorted(data)})
    return obj


def delete_tenant(db: Session, user: User, item_id: int) -> None:
    obj = tenants.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("tenant")
    tenants.delete(db, obj)
    audit.record(db, user, "delete", "tenant", item_id)
