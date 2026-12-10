# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.work_orders.repository import work_orders as work_orders_repo
from fdesk.domains.users.models import User

from .models import Comment
from .repository import comments
from .schemas import CommentCreate, CommentUpdate


def create_comment(db: Session, user: User, payload: CommentCreate) -> Comment:
    data = payload.model_dump()
    if data.get("work_order_id") is not None and work_orders_repo.get_for_org(db, user.org_id, data["work_order_id"]) is None:
        raise NotFound("work order")
    data["author_id"] = user.id
    obj = comments.create(db, user.org_id, data)
    audit.record(db, user, "create", "comment", obj.id)
    return obj


def update_comment(db: Session, user: User, item_id: int, payload: CommentUpdate) -> Comment:
    obj = comments.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("comment")
    data = payload.model_dump(exclude_unset=True)
    if data.get("work_order_id") is not None and work_orders_repo.get_for_org(db, user.org_id, data["work_order_id"]) is None:
        raise NotFound("work order")
    apply_updates(obj, data)
    audit.record(db, user, "update", "comment", obj.id, {"fields": sorted(data)})
    return obj


def delete_comment(db: Session, user: User, item_id: int) -> None:
    obj = comments.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("comment")
    comments.delete(db, obj)
    audit.record(db, user, "delete", "comment", item_id)
