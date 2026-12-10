# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import inspections
from .schemas import InspectionOut, InspectionCreate, InspectionUpdate
from . import service

router = APIRouter(prefix="/inspections", tags=["inspections"])


@router.get("", response_model=Page)
def list_inspections(params: PageParams = Depends(), building_id: int | None = None, status: str | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = inspections.list_for_org(db, user.org_id, params, building_id=building_id, status=status)
    page.items = [InspectionOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=InspectionOut)
def get_inspection(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = inspections.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("inspection")
    return obj


@router.post("", response_model=InspectionOut, status_code=status.HTTP_201_CREATED)
def create_inspection(payload: InspectionCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_inspection(db, user, payload)


@router.patch("/{item_id}", response_model=InspectionOut)
def update_inspection(item_id: int, payload: InspectionUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.update_inspection(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_inspection(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_inspection(db, user, item_id)
