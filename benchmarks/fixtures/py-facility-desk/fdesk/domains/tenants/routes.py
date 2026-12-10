# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import tenants
from .schemas import TenantOut, TenantCreate, TenantUpdate
from . import service

router = APIRouter(prefix="/tenants", tags=["tenants"])


@router.get("", response_model=Page)
def list_tenants(params: PageParams = Depends(), unit_id: int | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = tenants.list_for_org(db, user.org_id, params, unit_id=unit_id)
    page.items = [TenantOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=TenantOut)
def get_tenant(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = tenants.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("tenant")
    return obj


@router.post("", response_model=TenantOut, status_code=status.HTTP_201_CREATED)
def create_tenant(payload: TenantCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_tenant(db, user, payload)


@router.patch("/{item_id}", response_model=TenantOut)
def update_tenant(item_id: int, payload: TenantUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_tenant(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_tenant(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_tenant(db, user, item_id)
