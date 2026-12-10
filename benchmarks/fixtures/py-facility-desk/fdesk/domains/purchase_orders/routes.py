# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import purchase_orders
from .schemas import PurchaseOrderOut, PurchaseOrderCreate, PurchaseOrderUpdate
from . import service

router = APIRouter(prefix="/purchase-orders", tags=["purchase-orders"])


@router.get("", response_model=Page)
def list_purchase_orders(params: PageParams = Depends(), vendor_id: int | None = None, status: str | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = purchase_orders.list_for_org(db, user.org_id, params, vendor_id=vendor_id, status=status)
    page.items = [PurchaseOrderOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=PurchaseOrderOut)
def get_purchase_order(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = purchase_orders.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("purchase order")
    return obj


@router.post("", response_model=PurchaseOrderOut, status_code=status.HTTP_201_CREATED)
def create_purchase_order(payload: PurchaseOrderCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_purchase_order(db, user, payload)


@router.patch("/{item_id}", response_model=PurchaseOrderOut)
def update_purchase_order(item_id: int, payload: PurchaseOrderUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_purchase_order(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_purchase_order(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_purchase_order(db, user, item_id)
