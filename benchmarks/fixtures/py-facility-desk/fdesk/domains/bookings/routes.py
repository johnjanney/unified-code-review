# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import bookings
from .schemas import BookingOut, BookingCreate, BookingUpdate
from . import service

router = APIRouter(prefix="/bookings", tags=["bookings"])


@router.get("", response_model=Page)
def list_bookings(params: PageParams = Depends(), amenity_id: int | None = None, unit_id: int | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = bookings.list_for_org(db, user.org_id, params, amenity_id=amenity_id, unit_id=unit_id)
    page.items = [BookingOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=BookingOut)
def get_booking(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = bookings.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("booking")
    return obj


@router.post("", response_model=BookingOut, status_code=status.HTTP_201_CREATED)
def create_booking(payload: BookingCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_booking(db, user, payload)


@router.patch("/{item_id}", response_model=BookingOut)
def update_booking(item_id: int, payload: BookingUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.update_booking(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_booking(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_booking(db, user, item_id)
