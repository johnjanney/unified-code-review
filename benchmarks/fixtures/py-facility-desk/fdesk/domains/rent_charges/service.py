# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.leases.repository import leases as leases_repo
from fdesk.domains.users.models import User

from .models import RentCharge
from .repository import rent_charges
from .schemas import RentChargeCreate, RentChargeUpdate


def create_rent_charge(db: Session, user: User, payload: RentChargeCreate) -> RentCharge:
    data = payload.model_dump()
    if data.get("lease_id") is not None and leases_repo.get_for_org(db, user.org_id, data["lease_id"]) is None:
        raise NotFound("lease")
    obj = rent_charges.create(db, user.org_id, data)
    audit.record(db, user, "create", "rent_charge", obj.id)
    return obj


def update_rent_charge(db: Session, user: User, item_id: int, payload: RentChargeUpdate) -> RentCharge:
    obj = rent_charges.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("rent charge")
    data = payload.model_dump(exclude_unset=True)
    if data.get("lease_id") is not None and leases_repo.get_for_org(db, user.org_id, data["lease_id"]) is None:
        raise NotFound("lease")
    apply_updates(obj, data)
    audit.record(db, user, "update", "rent_charge", obj.id, {"fields": sorted(data)})
    return obj


def delete_rent_charge(db: Session, user: User, item_id: int) -> None:
    obj = rent_charges.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("rent charge")
    rent_charges.delete(db, obj)
    audit.record(db, user, "delete", "rent_charge", item_id)
