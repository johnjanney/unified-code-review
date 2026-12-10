# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import meters
from .schemas import MeterReadingOut, MeterReadingCreate, MeterReadingUpdate
from . import service

router = APIRouter(prefix="/meters", tags=["meters"])


@router.get("", response_model=Page)
def list_meters(params: PageParams = Depends(), unit_id: int | None = None, kind: str | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = meters.list_for_org(db, user.org_id, params, unit_id=unit_id, kind=kind)
    page.items = [MeterReadingOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=MeterReadingOut)
def get_meter_reading(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = meters.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("meter reading")
    return obj


@router.post("", response_model=MeterReadingOut, status_code=status.HTTP_201_CREATED)
def create_meter_reading(payload: MeterReadingCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_meter_reading(db, user, payload)


@router.patch("/{item_id}", response_model=MeterReadingOut)
def update_meter_reading(item_id: int, payload: MeterReadingUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.update_meter_reading(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_meter_reading(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_meter_reading(db, user, item_id)
