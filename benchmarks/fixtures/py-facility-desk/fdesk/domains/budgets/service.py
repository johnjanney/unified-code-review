# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.buildings.repository import buildings as buildings_repo
from fdesk.domains.users.models import User

from .models import Budget
from .repository import budgets
from .schemas import BudgetCreate, BudgetUpdate


def create_budget(db: Session, user: User, payload: BudgetCreate) -> Budget:
    data = payload.model_dump()
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    obj = budgets.create(db, user.org_id, data)
    audit.record(db, user, "create", "budget", obj.id)
    return obj


def update_budget(db: Session, user: User, item_id: int, payload: BudgetUpdate) -> Budget:
    obj = budgets.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("budget")
    data = payload.model_dump(exclude_unset=True)
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    apply_updates(obj, data)
    audit.record(db, user, "update", "budget", obj.id, {"fields": sorted(data)})
    return obj


def delete_budget(db: Session, user: User, item_id: int) -> None:
    obj = budgets.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("budget")
    budgets.delete(db, obj)
    audit.record(db, user, "delete", "budget", item_id)
