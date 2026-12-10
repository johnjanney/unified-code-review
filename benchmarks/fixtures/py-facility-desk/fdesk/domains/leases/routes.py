# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import leases
from .schemas import LeaseOut, LeaseCreate, LeaseUpdate
from . import service

router = APIRouter(prefix="/leases", tags=["leases"])


@router.get("", response_model=Page)
def list_leases(params: PageParams = Depends(), unit_id: int | None = None, tenant_id: int | None = None, status: str | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = leases.list_for_org(db, user.org_id, params, unit_id=unit_id, tenant_id=tenant_id, status=status)
    page.items = [LeaseOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=LeaseOut)
def get_lease(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = leases.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("lease")
    return obj


@router.post("", response_model=LeaseOut, status_code=status.HTTP_201_CREATED)
def create_lease(payload: LeaseCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_lease(db, user, payload)


@router.patch("/{item_id}", response_model=LeaseOut)
def update_lease(item_id: int, payload: LeaseUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_lease(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_lease(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_lease(db, user, item_id)
