# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import work_orders
from .schemas import WorkOrderOut, WorkOrderCreate, WorkOrderUpdate
from . import service

router = APIRouter(prefix="/work-orders", tags=["work-orders"])


@router.get("", response_model=Page)
def list_work_orders(params: PageParams = Depends(), building_id: int | None = None, status: str | None = None, priority: str | None = None, assignee_id: int | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = work_orders.list_for_org(db, user.org_id, params, building_id=building_id, status=status, priority=priority, assignee_id=assignee_id)
    page.items = [WorkOrderOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=WorkOrderOut)
def get_work_order(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = work_orders.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("work order")
    return obj


@router.post("", response_model=WorkOrderOut, status_code=status.HTTP_201_CREATED)
def create_work_order(payload: WorkOrderCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_work_order(db, user, payload)


@router.patch("/{item_id}", response_model=WorkOrderOut)
def update_work_order(item_id: int, payload: WorkOrderUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.update_work_order(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_work_order(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_work_order(db, user, item_id)
