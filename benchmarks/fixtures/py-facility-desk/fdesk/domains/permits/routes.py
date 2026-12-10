# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import permits
from .schemas import PermitOut, PermitCreate, PermitUpdate
from . import service

router = APIRouter(prefix="/permits", tags=["permits"])


@router.get("", response_model=Page)
def list_permits(params: PageParams = Depends(), building_id: int | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = permits.list_for_org(db, user.org_id, params, building_id=building_id)
    page.items = [PermitOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=PermitOut)
def get_permit(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = permits.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("permit")
    return obj


@router.post("", response_model=PermitOut, status_code=status.HTTP_201_CREATED)
def create_permit(payload: PermitCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_permit(db, user, payload)


@router.patch("/{item_id}", response_model=PermitOut)
def update_permit(item_id: int, payload: PermitUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_permit(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_permit(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_permit(db, user, item_id)
