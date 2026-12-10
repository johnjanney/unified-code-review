# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import violations
from .schemas import ViolationOut, ViolationCreate, ViolationUpdate
from . import service

router = APIRouter(prefix="/violations", tags=["violations"])


@router.get("", response_model=Page)
def list_violations(params: PageParams = Depends(), unit_id: int | None = None, resolved: bool | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = violations.list_for_org(db, user.org_id, params, unit_id=unit_id, resolved=resolved)
    page.items = [ViolationOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=ViolationOut)
def get_violation(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = violations.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("violation")
    return obj


@router.post("", response_model=ViolationOut, status_code=status.HTTP_201_CREATED)
def create_violation(payload: ViolationCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_violation(db, user, payload)


@router.patch("/{item_id}", response_model=ViolationOut)
def update_violation(item_id: int, payload: ViolationUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_violation(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_violation(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_violation(db, user, item_id)
