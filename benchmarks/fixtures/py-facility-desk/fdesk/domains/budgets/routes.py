# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import budgets
from .schemas import BudgetOut, BudgetCreate, BudgetUpdate
from . import service

router = APIRouter(prefix="/budgets", tags=["budgets"])


@router.get("", response_model=Page)
def list_budgets(params: PageParams = Depends(), building_id: int | None = None, year: int | None = None, category: str | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = budgets.list_for_org(db, user.org_id, params, building_id=building_id, year=year, category=category)
    page.items = [BudgetOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=BudgetOut)
def get_budget(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = budgets.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("budget")
    return obj


@router.post("", response_model=BudgetOut, status_code=status.HTTP_201_CREATED)
def create_budget(payload: BudgetCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_budget(db, user, payload)


@router.patch("/{item_id}", response_model=BudgetOut)
def update_budget(item_id: int, payload: BudgetUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_budget(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_budget(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_budget(db, user, item_id)
