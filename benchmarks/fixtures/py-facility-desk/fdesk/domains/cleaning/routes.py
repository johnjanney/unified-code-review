# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import cleaning
from .schemas import CleaningTaskOut, CleaningTaskCreate, CleaningTaskUpdate
from . import service

router = APIRouter(prefix="/cleaning", tags=["cleaning"])


@router.get("", response_model=Page)
def list_cleaning(params: PageParams = Depends(), building_id: int | None = None, vendor_id: int | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = cleaning.list_for_org(db, user.org_id, params, building_id=building_id, vendor_id=vendor_id)
    page.items = [CleaningTaskOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=CleaningTaskOut)
def get_cleaning_task(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = cleaning.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("cleaning task")
    return obj


@router.post("", response_model=CleaningTaskOut, status_code=status.HTTP_201_CREATED)
def create_cleaning_task(payload: CleaningTaskCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_cleaning_task(db, user, payload)


@router.patch("/{item_id}", response_model=CleaningTaskOut)
def update_cleaning_task(item_id: int, payload: CleaningTaskUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.update_cleaning_task(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_cleaning_task(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_cleaning_task(db, user, item_id)
