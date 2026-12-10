# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import assets
from .schemas import AssetOut, AssetCreate, AssetUpdate
from . import service

router = APIRouter(prefix="/assets", tags=["assets"])


@router.get("", response_model=Page)
def list_assets(params: PageParams = Depends(), building_id: int | None = None, kind: str | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = assets.list_for_org(db, user.org_id, params, building_id=building_id, kind=kind)
    page.items = [AssetOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=AssetOut)
def get_asset(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = assets.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("asset")
    return obj


@router.post("", response_model=AssetOut, status_code=status.HTTP_201_CREATED)
def create_asset(payload: AssetCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_asset(db, user, payload)


@router.patch("/{item_id}", response_model=AssetOut)
def update_asset(item_id: int, payload: AssetUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.update_asset(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_asset(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_asset(db, user, item_id)
