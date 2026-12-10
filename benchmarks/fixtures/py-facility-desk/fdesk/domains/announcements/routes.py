# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import announcements
from .schemas import AnnouncementOut, AnnouncementCreate, AnnouncementUpdate
from . import service

router = APIRouter(prefix="/announcements", tags=["announcements"])


@router.get("", response_model=Page)
def list_announcements(params: PageParams = Depends(), building_id: int | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = announcements.list_for_org(db, user.org_id, params, building_id=building_id)
    page.items = [AnnouncementOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=AnnouncementOut)
def get_announcement(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = announcements.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("announcement")
    return obj


@router.post("", response_model=AnnouncementOut, status_code=status.HTTP_201_CREATED)
def create_announcement(payload: AnnouncementCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_announcement(db, user, payload)


@router.patch("/{item_id}", response_model=AnnouncementOut)
def update_announcement(item_id: int, payload: AnnouncementUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_announcement(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_announcement(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_announcement(db, user, item_id)
