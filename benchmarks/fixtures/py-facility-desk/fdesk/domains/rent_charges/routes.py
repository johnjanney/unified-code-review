# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import rent_charges
from .schemas import RentChargeOut, RentChargeCreate, RentChargeUpdate
from . import service

router = APIRouter(prefix="/rent-charges", tags=["rent-charges"])


@router.get("", response_model=Page)
def list_rent_charges(params: PageParams = Depends(), lease_id: int | None = None, paid: bool | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = rent_charges.list_for_org(db, user.org_id, params, lease_id=lease_id, paid=paid)
    page.items = [RentChargeOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=RentChargeOut)
def get_rent_charge(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = rent_charges.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("rent charge")
    return obj


@router.post("", response_model=RentChargeOut, status_code=status.HTTP_201_CREATED)
def create_rent_charge(payload: RentChargeCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_rent_charge(db, user, payload)


@router.patch("/{item_id}", response_model=RentChargeOut)
def update_rent_charge(item_id: int, payload: RentChargeUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_rent_charge(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_rent_charge(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_rent_charge(db, user, item_id)
