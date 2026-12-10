# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Flag work orders that are past their service-level target."""
from datetime import datetime, timezone

from sqlalchemy import select

from fdesk.core.tasks import job
from fdesk.core.timeutil import SLA_HOURS, add_business_hours
from fdesk.db import SessionLocal
from fdesk.domains.notifications.models import Notification
from fdesk.domains.work_orders.models import WorkOrder

OPEN_STATES = ("open", "assigned", "in_progress")


@job("sla-check", every_minutes=15)
def flag_overdue() -> None:
    now = datetime.now(timezone.utc)
    with SessionLocal() as db:
        orders = db.scalars(select(WorkOrder).where(WorkOrder.status.in_(OPEN_STATES))).all()
        for order in orders:
            target = order.due_at or add_business_hours(order.created_at, SLA_HOURS.get(order.priority, 40))
            if target >= now or order.assignee_id is None:
                continue
            already = db.scalar(select(Notification.id).where(
                Notification.user_id == order.assignee_id,
                Notification.kind == "overdue",
                Notification.link == f"/work-orders/{order.id}",
            ))
            if already is None:
                db.add(Notification(org_id=order.org_id, user_id=order.assignee_id, kind="overdue",
                                    message=f"Overdue: {order.title}"[:500], link=f"/work-orders/{order.id}", read=False))
        db.commit()
