# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy import update
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .models import Notification
from .repository import notifications
from .schemas import NotificationOut

router = APIRouter(prefix="/notifications", tags=["notifications"])


@router.get("", response_model=Page)
def list_notifications(params: PageParams = Depends(), read: bool | None = None, db: Session = Depends(get_db),
                       user: User = Depends(current_user)):
    page = notifications.list_for_org(db, user.org_id, params, user_id=user.id, read=read)
    page.items = [NotificationOut.model_validate(x) for x in page.items]
    return page


@router.post("/{item_id}/read", status_code=status.HTTP_204_NO_CONTENT)
def mark_read(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = notifications.get_for_org(db, user.org_id, item_id)
    if obj is None or obj.user_id != user.id:
        raise NotFound("notification")
    obj.read = True


@router.post("/read-all", status_code=status.HTTP_204_NO_CONTENT)
def mark_all_read(db: Session = Depends(get_db), user: User = Depends(current_user)):
    db.execute(update(Notification).where(Notification.org_id == user.org_id, Notification.user_id == user.id).values(read=True))
