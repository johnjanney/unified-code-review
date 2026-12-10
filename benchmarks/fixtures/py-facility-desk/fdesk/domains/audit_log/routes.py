# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import audit_log
from .schemas import AuditEntryOut

router = APIRouter(prefix="/audit-log", tags=["audit-log"])


@router.get("", response_model=Page)
def list_audit_log(params: PageParams = Depends(), db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = audit_log.list_for_org(db, user.org_id, params)
    page.items = [AuditEntryOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=AuditEntryOut)
def get_audit_entry(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = audit_log.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("audit entry")
    return obj
