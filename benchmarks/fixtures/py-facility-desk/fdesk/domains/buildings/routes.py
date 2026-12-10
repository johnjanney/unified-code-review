# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import buildings
from .schemas import BuildingOut, BuildingCreate, BuildingUpdate
from . import service

router = APIRouter(prefix="/buildings", tags=["buildings"])


@router.get("", response_model=Page)
def list_buildings(params: PageParams = Depends(), city: str | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = buildings.list_for_org(db, user.org_id, params, city=city)
    page.items = [BuildingOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=BuildingOut)
def get_building(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = buildings.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("building")
    return obj


@router.post("", response_model=BuildingOut, status_code=status.HTTP_201_CREATED)
def create_building(payload: BuildingCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_building(db, user, payload)


@router.patch("/{item_id}", response_model=BuildingOut)
def update_building(item_id: int, payload: BuildingUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_building(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_building(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_building(db, user, item_id)
