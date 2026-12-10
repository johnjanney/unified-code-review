# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import schedules
from .schemas import ScheduleOut, ScheduleCreate, ScheduleUpdate
from . import service

router = APIRouter(prefix="/schedules", tags=["schedules"])


@router.get("", response_model=Page)
def list_schedules(params: PageParams = Depends(), asset_id: int | None = None, active: bool | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = schedules.list_for_org(db, user.org_id, params, asset_id=asset_id, active=active)
    page.items = [ScheduleOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=ScheduleOut)
def get_schedule(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = schedules.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("schedule")
    return obj


@router.post("", response_model=ScheduleOut, status_code=status.HTTP_201_CREATED)
def create_schedule(payload: ScheduleCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_schedule(db, user, payload)


@router.patch("/{item_id}", response_model=ScheduleOut)
def update_schedule(item_id: int, payload: ScheduleUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_schedule(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_schedule(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_schedule(db, user, item_id)
