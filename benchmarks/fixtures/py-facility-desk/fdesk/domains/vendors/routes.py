# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import vendors
from .schemas import VendorOut, VendorCreate, VendorUpdate
from . import service

router = APIRouter(prefix="/vendors", tags=["vendors"])


@router.get("", response_model=Page)
def list_vendors(params: PageParams = Depends(), trade: str | None = None, active: bool | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = vendors.list_for_org(db, user.org_id, params, trade=trade, active=active)
    page.items = [VendorOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=VendorOut)
def get_vendor(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = vendors.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("vendor")
    return obj


@router.post("", response_model=VendorOut, status_code=status.HTTP_201_CREATED)
def create_vendor(payload: VendorCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_vendor(db, user, payload)


@router.patch("/{item_id}", response_model=VendorOut)
def update_vendor(item_id: int, payload: VendorUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_vendor(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_vendor(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_vendor(db, user, item_id)
