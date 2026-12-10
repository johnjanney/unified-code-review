# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Email scheduled reports to their recipients as CSV attachments."""
import logging
from datetime import datetime, timedelta, timezone

from sqlalchemy import select

from fdesk.core import mail
from fdesk.core.tasks import job
from fdesk.db import SessionLocal
from fdesk.domains.reports.models import SavedReport
from fdesk.domains.reports.repository import run_report
from fdesk.domains.reports.service import to_csv

log = logging.getLogger("fdesk.jobs.digest")

PERIOD = {"daily": timedelta(days=1), "weekly": timedelta(days=7), "monthly": timedelta(days=30)}


def due(report: SavedReport, now: datetime) -> bool:
    if report.schedule not in PERIOD or not report.recipients:
        return False
    return report.last_sent_at is None or now - report.last_sent_at >= PERIOD[report.schedule]


@job("report-digest", every_minutes=60)
def send_due_reports() -> None:
    now = datetime.now(timezone.utc)
    with SessionLocal() as db:
        for report in db.scalars(select(SavedReport).where(SavedReport.schedule.is_not(None))).all():
            if not due(report, now):
                continue
            try:
                rows = run_report(db, report.org_id, report.entity, report.sort, limit=5000)
                columns = report.columns or (sorted(rows[0]) if rows else [])
                mail.send(report.recipients, f"Report: {report.name}", f"{len(rows)} rows attached.",
                          attachments=[(f"report-{report.id}.csv", to_csv(rows, columns), "text/csv")])
                report.last_sent_at = now
                db.commit()
            except Exception:
                db.rollback()
                log.exception("digest failed", extra={"fields": {"report_id": report.id}})
