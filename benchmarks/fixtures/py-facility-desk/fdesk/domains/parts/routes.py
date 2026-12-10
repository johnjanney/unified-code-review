# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import parts
from .schemas import PartOut, PartCreate, PartUpdate
from . import service

router = APIRouter(prefix="/parts", tags=["parts"])


@router.get("", response_model=Page)
def list_parts(params: PageParams = Depends(), sku: str | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = parts.list_for_org(db, user.org_id, params, sku=sku)
    page.items = [PartOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=PartOut)
def get_part(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = parts.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("part")
    return obj


@router.post("", response_model=PartOut, status_code=status.HTTP_201_CREATED)
def create_part(payload: PartCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_part(db, user, payload)


@router.patch("/{item_id}", response_model=PartOut)
def update_part(item_id: int, payload: PartUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.update_part(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_part(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_part(db, user, item_id)
