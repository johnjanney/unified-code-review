# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Body, Depends, Query, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from . import service
from .repository import invoices
from .schemas import InvoiceCreate, InvoiceOut, InvoiceUpdate

router = APIRouter(prefix="/invoices", tags=["invoices"])


@router.get("", response_model=Page)
def list_invoices(params: PageParams = Depends(), vendor_id: int | None = None, invoice_status: str | None = Query(None, alias="status"),
                  work_order_id: int | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = invoices.list_for_org(db, user.org_id, params, vendor_id=vendor_id, status=invoice_status, work_order_id=work_order_id)
    page.items = [InvoiceOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=InvoiceOut)
def get_invoice(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = invoices.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("invoice")
    return obj


@router.post("", response_model=InvoiceOut, status_code=status.HTTP_201_CREATED)
def create_invoice(payload: InvoiceCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_invoice(db, user, payload)


@router.patch("/{item_id}", response_model=InvoiceOut)
def update_invoice(item_id: int, payload: InvoiceUpdate, db: Session = Depends(get_db),
                   user: User = Depends(require_role("technician"))):
    return service.update_invoice(db, user, item_id, payload)


@router.post("/{item_id}/submit", response_model=InvoiceOut)
def submit_invoice(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.submit_invoice(db, user, item_id)


@router.post("/{item_id}/approve", response_model=InvoiceOut)
def approve_invoice(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.approve_invoice(db, user, item_id)


@router.post("/{item_id}/reject", response_model=InvoiceOut)
def reject_invoice(item_id: int, reason: str = Body(..., embed=True, max_length=500), db: Session = Depends(get_db),
                   user: User = Depends(require_role("manager"))):
    return service.reject_invoice(db, user, item_id, reason)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_invoice(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    service.delete_invoice(db, user, item_id)
