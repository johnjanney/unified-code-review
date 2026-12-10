# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import units
from .schemas import UnitOut, UnitCreate, UnitUpdate
from . import service

router = APIRouter(prefix="/units", tags=["units"])


@router.get("", response_model=Page)
def list_units(params: PageParams = Depends(), building_id: int | None = None, occupied: bool | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = units.list_for_org(db, user.org_id, params, building_id=building_id, occupied=occupied)
    page.items = [UnitOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=UnitOut)
def get_unit(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = units.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("unit")
    return obj


@router.post("", response_model=UnitOut, status_code=status.HTTP_201_CREATED)
def create_unit(payload: UnitCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_unit(db, user, payload)


@router.patch("/{item_id}", response_model=UnitOut)
def update_unit(item_id: int, payload: UnitUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_unit(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_unit(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_unit(db, user, item_id)
