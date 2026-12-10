# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import parking
from .schemas import ParkingSpaceOut, ParkingSpaceCreate, ParkingSpaceUpdate
from . import service

router = APIRouter(prefix="/parking", tags=["parking"])


@router.get("", response_model=Page)
def list_parking(params: PageParams = Depends(), building_id: int | None = None, ev_charger: bool | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = parking.list_for_org(db, user.org_id, params, building_id=building_id, ev_charger=ev_charger)
    page.items = [ParkingSpaceOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=ParkingSpaceOut)
def get_parking_space(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = parking.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("parking space")
    return obj


@router.post("", response_model=ParkingSpaceOut, status_code=status.HTTP_201_CREATED)
def create_parking_space(payload: ParkingSpaceCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_parking_space(db, user, payload)


@router.patch("/{item_id}", response_model=ParkingSpaceOut)
def update_parking_space(item_id: int, payload: ParkingSpaceUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_parking_space(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_parking_space(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_parking_space(db, user, item_id)
