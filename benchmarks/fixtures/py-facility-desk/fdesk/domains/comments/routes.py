# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import comments
from .schemas import CommentOut, CommentCreate, CommentUpdate
from . import service

router = APIRouter(prefix="/comments", tags=["comments"])


@router.get("", response_model=Page)
def list_comments(params: PageParams = Depends(), work_order_id: int | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = comments.list_for_org(db, user.org_id, params, work_order_id=work_order_id)
    page.items = [CommentOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=CommentOut)
def get_comment(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = comments.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("comment")
    return obj


@router.post("", response_model=CommentOut, status_code=status.HTTP_201_CREATED)
def create_comment(payload: CommentCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_comment(db, user, payload)


@router.patch("/{item_id}", response_model=CommentOut)
def update_comment(item_id: int, payload: CommentUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.update_comment(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_comment(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    service.delete_comment(db, user, item_id)
