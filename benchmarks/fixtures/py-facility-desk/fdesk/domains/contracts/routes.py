# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import contracts
from .schemas import ContractOut, ContractCreate, ContractUpdate
from . import service

router = APIRouter(prefix="/contracts", tags=["contracts"])


@router.get("", response_model=Page)
def list_contracts(params: PageParams = Depends(), vendor_id: int | None = None, building_id: int | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = contracts.list_for_org(db, user.org_id, params, vendor_id=vendor_id, building_id=building_id)
    page.items = [ContractOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=ContractOut)
def get_contract(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = contracts.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("contract")
    return obj


@router.post("", response_model=ContractOut, status_code=status.HTTP_201_CREATED)
def create_contract(payload: ContractCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_contract(db, user, payload)


@router.patch("/{item_id}", response_model=ContractOut)
def update_contract(item_id: int, payload: ContractUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_contract(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_contract(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_contract(db, user, item_id)
