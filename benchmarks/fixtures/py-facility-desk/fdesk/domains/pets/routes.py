# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import pets
from .schemas import PetOut, PetCreate, PetUpdate
from . import service

router = APIRouter(prefix="/pets", tags=["pets"])


@router.get("", response_model=Page)
def list_pets(params: PageParams = Depends(), unit_id: int | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = pets.list_for_org(db, user.org_id, params, unit_id=unit_id)
    page.items = [PetOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=PetOut)
def get_pet(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = pets.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("pet")
    return obj


@router.post("", response_model=PetOut, status_code=status.HTTP_201_CREATED)
def create_pet(payload: PetCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_pet(db, user, payload)


@router.patch("/{item_id}", response_model=PetOut)
def update_pet(item_id: int, payload: PetUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.update_pet(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_pet(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_pet(db, user, item_id)
