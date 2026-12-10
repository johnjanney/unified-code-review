# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import documents
from .schemas import DocumentRecordOut, DocumentRecordCreate, DocumentRecordUpdate
from . import service

router = APIRouter(prefix="/documents", tags=["documents"])


@router.get("", response_model=Page)
def list_documents(params: PageParams = Depends(), building_id: int | None = None, category: str | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = documents.list_for_org(db, user.org_id, params, building_id=building_id, category=category)
    page.items = [DocumentRecordOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=DocumentRecordOut)
def get_document(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = documents.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("document")
    return obj


@router.post("", response_model=DocumentRecordOut, status_code=status.HTTP_201_CREATED)
def create_document(payload: DocumentRecordCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_document(db, user, payload)


@router.patch("/{item_id}", response_model=DocumentRecordOut)
def update_document(item_id: int, payload: DocumentRecordUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_document(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_document(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_document(db, user, item_id)
