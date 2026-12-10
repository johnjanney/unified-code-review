# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.buildings.repository import buildings as buildings_repo
from fdesk.domains.users.models import User

from .models import EnergyBill
from .repository import energy
from .schemas import EnergyBillCreate, EnergyBillUpdate


def create_energy_bill(db: Session, user: User, payload: EnergyBillCreate) -> EnergyBill:
    data = payload.model_dump()
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    obj = energy.create(db, user.org_id, data)
    audit.record(db, user, "create", "energy_bill", obj.id)
    return obj


def update_energy_bill(db: Session, user: User, item_id: int, payload: EnergyBillUpdate) -> EnergyBill:
    obj = energy.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("energy bill")
    data = payload.model_dump(exclude_unset=True)
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    apply_updates(obj, data)
    audit.record(db, user, "update", "energy_bill", obj.id, {"fields": sorted(data)})
    return obj


def delete_energy_bill(db: Session, user: User, item_id: int) -> None:
    obj = energy.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("energy bill")
    energy.delete(db, obj)
    audit.record(db, user, "delete", "energy_bill", item_id)
