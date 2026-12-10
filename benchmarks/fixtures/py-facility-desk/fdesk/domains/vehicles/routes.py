# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import vehicles
from .schemas import VehicleOut, VehicleCreate, VehicleUpdate
from . import service

router = APIRouter(prefix="/vehicles", tags=["vehicles"])


@router.get("", response_model=Page)
def list_vehicles(params: PageParams = Depends(), unit_id: int | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = vehicles.list_for_org(db, user.org_id, params, unit_id=unit_id)
    page.items = [VehicleOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=VehicleOut)
def get_vehicle(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = vehicles.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("vehicle")
    return obj


@router.post("", response_model=VehicleOut, status_code=status.HTTP_201_CREATED)
def create_vehicle(payload: VehicleCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_vehicle(db, user, payload)


@router.patch("/{item_id}", response_model=VehicleOut)
def update_vehicle(item_id: int, payload: VehicleUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.update_vehicle(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_vehicle(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_vehicle(db, user, item_id)
