# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import energy
from .schemas import EnergyBillOut, EnergyBillCreate, EnergyBillUpdate
from . import service

router = APIRouter(prefix="/energy", tags=["energy"])


@router.get("", response_model=Page)
def list_energy(params: PageParams = Depends(), building_id: int | None = None, kind: str | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = energy.list_for_org(db, user.org_id, params, building_id=building_id, kind=kind)
    page.items = [EnergyBillOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=EnergyBillOut)
def get_energy_bill(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = energy.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("energy bill")
    return obj


@router.post("", response_model=EnergyBillOut, status_code=status.HTTP_201_CREATED)
def create_energy_bill(payload: EnergyBillCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_energy_bill(db, user, payload)


@router.patch("/{item_id}", response_model=EnergyBillOut)
def update_energy_bill(item_id: int, payload: EnergyBillUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_energy_bill(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_energy_bill(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_energy_bill(db, user, item_id)
