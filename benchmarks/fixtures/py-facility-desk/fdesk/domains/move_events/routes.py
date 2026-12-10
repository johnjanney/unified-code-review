# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import move_events
from .schemas import MoveEventOut, MoveEventCreate, MoveEventUpdate
from . import service

router = APIRouter(prefix="/move-events", tags=["move-events"])


@router.get("", response_model=Page)
def list_move_events(params: PageParams = Depends(), unit_id: int | None = None, kind: str | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = move_events.list_for_org(db, user.org_id, params, unit_id=unit_id, kind=kind)
    page.items = [MoveEventOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=MoveEventOut)
def get_move_event(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = move_events.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("move event")
    return obj


@router.post("", response_model=MoveEventOut, status_code=status.HTTP_201_CREATED)
def create_move_event(payload: MoveEventCreate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.create_move_event(db, user, payload)


@router.patch("/{item_id}", response_model=MoveEventOut)
def update_move_event(item_id: int, payload: MoveEventUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.update_move_event(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_move_event(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_move_event(db, user, item_id)
