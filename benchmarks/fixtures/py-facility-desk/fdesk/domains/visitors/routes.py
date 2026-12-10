# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import visitors
from .schemas import VisitorOut, VisitorCreate, VisitorUpdate
from . import service

router = APIRouter(prefix="/visitors", tags=["visitors"])


@router.get("", response_model=Page)
def list_visitors(params: PageParams = Depends(), building_id: int | None = None, expected_on: str | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = visitors.list_for_org(db, user.org_id, params, building_id=building_id, expected_on=expected_on)
    page.items = [VisitorOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=VisitorOut)
def get_visitor(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = visitors.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("visitor")
    return obj


@router.post("", response_model=VisitorOut, status_code=status.HTTP_201_CREATED)
def create_visitor(payload: VisitorCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_visitor(db, user, payload)


@router.patch("/{item_id}", response_model=VisitorOut)
def update_visitor(item_id: int, payload: VisitorUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.update_visitor(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_visitor(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_visitor(db, user, item_id)
