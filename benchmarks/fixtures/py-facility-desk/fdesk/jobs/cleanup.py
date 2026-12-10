# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Remove expired password resets and read notifications older than 90 days."""
from datetime import datetime, timedelta, timezone

from sqlalchemy import delete

from fdesk.core.tasks import job
from fdesk.db import SessionLocal
from fdesk.domains.auth.models import PasswordReset
from fdesk.domains.notifications.models import Notification


@job("cleanup", every_minutes=24 * 60)
def cleanup() -> None:
    now = datetime.now(timezone.utc)
    with SessionLocal() as db:
        db.execute(delete(PasswordReset).where(PasswordReset.expires_at < now - timedelta(days=1)))
        db.execute(delete(Notification).where(Notification.read.is_(True), Notification.created_at < now - timedelta(days=90)))
        db.commit()
