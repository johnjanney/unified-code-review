# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import amenities
from .schemas import AmenityOut, AmenityCreate, AmenityUpdate
from . import service

router = APIRouter(prefix="/amenities", tags=["amenities"])


@router.get("", response_model=Page)
def list_amenities(params: PageParams = Depends(), building_id: int | None = None, bookable: bool | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = amenities.list_for_org(db, user.org_id, params, building_id=building_id, bookable=bookable)
    page.items = [AmenityOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=AmenityOut)
def get_amenitie(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = amenities.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("amenitie")
    return obj


@router.post("", response_model=AmenityOut, status_code=status.HTTP_201_CREATED)
def create_amenitie(payload: AmenityCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_amenitie(db, user, payload)


@router.patch("/{item_id}", response_model=AmenityOut)
def update_amenitie(item_id: int, payload: AmenityUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_amenitie(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_amenitie(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_amenitie(db, user, item_id)
