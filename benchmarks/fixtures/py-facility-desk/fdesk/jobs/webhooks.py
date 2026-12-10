# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Deliver queued integration events."""
import logging

from sqlalchemy import select

from fdesk.core import urls
from fdesk.core.tasks import job
from fdesk.db import SessionLocal
from fdesk.domains.audit_log.models import AuditEntry
from fdesk.domains.integrations.service import active_for_event, deliver

log = logging.getLogger("fdesk.jobs.webhooks")
EVENTS = {("create", "work_order"): "work_order.created", ("status", "work_order"): "work_order.status",
          ("approve", "invoice"): "invoice.approved"}
_last_seen = 0


@job("webhook-delivery", every_minutes=1)
def deliver_events() -> None:
    global _last_seen
    with SessionLocal() as db:
        entries = db.scalars(select(AuditEntry).where(AuditEntry.id > _last_seen).order_by(AuditEntry.id).limit(500)).all()
        for entry in entries:
            _last_seen = entry.id
            event = EVENTS.get((entry.action, entry.entity))
            if event is None:
                continue
            for integration in active_for_event(db, entry.org_id, event):
                try:
                    integration.last_status = deliver(integration, event, {"id": entry.entity_id, **(entry.detail or {})})
                except (urls.UnsafeUrl, OSError) as exc:
                    log.warning("delivery failed", extra={"fields": {"integration": integration.id, "error": str(exc)}})
        db.commit()
