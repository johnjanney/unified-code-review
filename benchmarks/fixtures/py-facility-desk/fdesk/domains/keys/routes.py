# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import keys
from .schemas import KeyRecordOut, KeyRecordCreate, KeyRecordUpdate
from . import service

router = APIRouter(prefix="/keys", tags=["keys"])


@router.get("", response_model=Page)
def list_keys(params: PageParams = Depends(), unit_id: int | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = keys.list_for_org(db, user.org_id, params, unit_id=unit_id)
    page.items = [KeyRecordOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=KeyRecordOut)
def get_key_record(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = keys.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("key record")
    return obj


@router.post("", response_model=KeyRecordOut, status_code=status.HTTP_201_CREATED)
def create_key_record(payload: KeyRecordCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_key_record(db, user, payload)


@router.patch("/{item_id}", response_model=KeyRecordOut)
def update_key_record(item_id: int, payload: KeyRecordUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.update_key_record(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_key_record(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_key_record(db, user, item_id)
