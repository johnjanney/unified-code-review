# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Audit trail for changes made through the API."""
from typing import Any

from sqlalchemy.orm import Session

from fdesk.domains.audit_log.models import AuditEntry


def record(db: Session, user: Any, action: str, entity: str, entity_id: int | None, detail: dict | None = None) -> None:
    db.add(AuditEntry(
        org_id=user.org_id,
        user_id=user.id,
        action=action,
        entity=entity,
        entity_id=entity_id,
        detail=detail or {},
    ))
