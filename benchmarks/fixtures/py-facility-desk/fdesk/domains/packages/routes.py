# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import packages
from .schemas import PackageOut, PackageCreate, PackageUpdate
from . import service

router = APIRouter(prefix="/packages", tags=["packages"])


@router.get("", response_model=Page)
def list_packages(params: PageParams = Depends(), building_id: int | None = None, unit_id: int | None = None, picked_up: bool | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = packages.list_for_org(db, user.org_id, params, building_id=building_id, unit_id=unit_id, picked_up=picked_up)
    page.items = [PackageOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=PackageOut)
def get_package(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = packages.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("package")
    return obj


@router.post("", response_model=PackageOut, status_code=status.HTTP_201_CREATED)
def create_package(payload: PackageCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_package(db, user, payload)


@router.patch("/{item_id}", response_model=PackageOut)
def update_package(item_id: int, payload: PackageUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.update_package(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_package(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_package(db, user, item_id)
