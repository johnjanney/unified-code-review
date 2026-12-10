# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import part_usages
from .schemas import PartUsageOut, PartUsageCreate, PartUsageUpdate
from . import service

router = APIRouter(prefix="/part-usages", tags=["part-usages"])


@router.get("", response_model=Page)
def list_part_usages(params: PageParams = Depends(), part_id: int | None = None, work_order_id: int | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = part_usages.list_for_org(db, user.org_id, params, part_id=part_id, work_order_id=work_order_id)
    page.items = [PartUsageOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=PartUsageOut)
def get_part_usage(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = part_usages.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("part usage")
    return obj


@router.post("", response_model=PartUsageOut, status_code=status.HTTP_201_CREATED)
def create_part_usage(payload: PartUsageCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_part_usage(db, user, payload)


@router.patch("/{item_id}", response_model=PartUsageOut)
def update_part_usage(item_id: int, payload: PartUsageUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.update_part_usage(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_part_usage(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_part_usage(db, user, item_id)
