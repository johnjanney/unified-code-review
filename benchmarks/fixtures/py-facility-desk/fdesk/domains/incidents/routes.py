# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import incidents
from .schemas import IncidentOut, IncidentCreate, IncidentUpdate
from . import service

router = APIRouter(prefix="/incidents", tags=["incidents"])


@router.get("", response_model=Page)
def list_incidents(params: PageParams = Depends(), building_id: int | None = None, kind: str | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = incidents.list_for_org(db, user.org_id, params, building_id=building_id, kind=kind)
    page.items = [IncidentOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=IncidentOut)
def get_incident(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = incidents.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("incident")
    return obj


@router.post("", response_model=IncidentOut, status_code=status.HTTP_201_CREATED)
def create_incident(payload: IncidentCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_incident(db, user, payload)


@router.patch("/{item_id}", response_model=IncidentOut)
def update_incident(item_id: int, payload: IncidentUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.update_incident(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_incident(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_incident(db, user, item_id)
