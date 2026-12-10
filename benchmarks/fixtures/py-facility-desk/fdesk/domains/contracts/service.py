# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.buildings.repository import buildings as buildings_repo
from fdesk.domains.vendors.repository import vendors as vendors_repo
from fdesk.domains.users.models import User

from .models import Contract
from .repository import contracts
from .schemas import ContractCreate, ContractUpdate


def create_contract(db: Session, user: User, payload: ContractCreate) -> Contract:
    data = payload.model_dump()
    if data.get("vendor_id") is not None and vendors_repo.get_for_org(db, user.org_id, data["vendor_id"]) is None:
        raise NotFound("vendor")
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    obj = contracts.create(db, user.org_id, data)
    audit.record(db, user, "create", "contract", obj.id)
    return obj


def update_contract(db: Session, user: User, item_id: int, payload: ContractUpdate) -> Contract:
    obj = contracts.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("contract")
    data = payload.model_dump(exclude_unset=True)
    if data.get("vendor_id") is not None and vendors_repo.get_for_org(db, user.org_id, data["vendor_id"]) is None:
        raise NotFound("vendor")
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    apply_updates(obj, data)
    audit.record(db, user, "update", "contract", obj.id, {"fields": sorted(data)})
    return obj


def delete_contract(db: Session, user: User, item_id: int) -> None:
    obj = contracts.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("contract")
    contracts.delete(db, obj)
    audit.record(db, user, "delete", "contract", item_id)
