# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Create work orders from preventive-maintenance schedules that are due."""
from datetime import date, timedelta

from sqlalchemy import select

from fdesk.core.tasks import job
from fdesk.db import SessionLocal
from fdesk.domains.assets.models import Asset
from fdesk.domains.schedules.models import Schedule
from fdesk.domains.work_orders.models import WorkOrder


@job("maintenance-reminders", every_minutes=24 * 60)
def create_due_work_orders() -> None:
    today = date.today()
    with SessionLocal() as db:
        for schedule in db.scalars(select(Schedule).where(Schedule.active.is_(True), Schedule.next_due <= today)).all():
            asset = db.get(Asset, schedule.asset_id)
            if asset is None or asset.org_id != schedule.org_id:
                continue
            db.add(WorkOrder(org_id=schedule.org_id, building_id=asset.building_id, unit_id=asset.unit_id, asset_id=asset.id,
                             title=f"Scheduled: {schedule.title}"[:200], description=schedule.checklist or "",
                             priority="normal", status="open", reported_by=None))
            schedule.next_due = today + timedelta(days=max(schedule.every_days, 1))
        db.commit()
