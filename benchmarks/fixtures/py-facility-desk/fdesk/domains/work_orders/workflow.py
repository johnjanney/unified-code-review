# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Allowed status changes for work orders, and the notifications they send."""
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.errors import Conflict, NotFound
from fdesk.domains.notifications.models import Notification
from fdesk.domains.users.models import User
from fdesk.domains.users.repository import users as users_repo

from .models import WorkOrder
from .repository import work_orders

TRANSITIONS = {
    "open": {"assigned", "cancelled"},
    "assigned": {"in_progress", "on_hold", "open", "cancelled"},
    "in_progress": {"on_hold", "done"},
    "on_hold": {"in_progress", "cancelled"},
    "done": set(),
    "cancelled": set(),
}


def change_status(db: Session, user: User, item_id: int, new_status: str, assignee_id: int | None = None) -> WorkOrder:
    order = work_orders.get_for_org(db, user.org_id, item_id)
    if order is None:
        raise NotFound("work order")
    if new_status not in TRANSITIONS.get(order.status, set()):
        raise Conflict(f"Cannot move a work order from {order.status} to {new_status}")
    if new_status == "assigned":
        assignee = users_repo.get_for_org(db, user.org_id, assignee_id) if assignee_id else None
        if assignee is None:
            raise NotFound("assignee")
        order.assignee_id = assignee.id
        db.add(Notification(org_id=user.org_id, user_id=assignee.id, kind="assigned",
                            message=f"You were assigned: {order.title}"[:500], link=f"/work-orders/{order.id}", read=False))
    if new_status in ("done", "cancelled"):
        order.closed_at = datetime.now(timezone.utc)
    previous, order.status = order.status, new_status
    audit.record(db, user, "status", "work_order", order.id, {"from": previous, "to": new_status})
    return order
