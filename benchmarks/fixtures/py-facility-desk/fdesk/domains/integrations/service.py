# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import hashlib
import hmac
import json
import secrets
import time

from sqlalchemy import select
from sqlalchemy.orm import Session

from fdesk.core import audit, urls
from fdesk.core.crud import apply_updates
from fdesk.core.errors import BadRequest, NotFound
from fdesk.domains.users.models import User

from .models import Integration
from .repository import integrations
from .schemas import IntegrationCreate, IntegrationUpdate


def sign(secret: str, body: bytes, timestamp: int) -> str:
    return hmac.new(secret.encode(), f"{timestamp}.".encode() + body, hashlib.sha256).hexdigest()


def verify(secret: str, body: bytes, timestamp: int, signature: str, tolerance: int = 300) -> bool:
    if abs(time.time() - timestamp) > tolerance:
        return False
    return hmac.compare_digest(sign(secret, body, timestamp), signature)


def create_integration(db: Session, user: User, payload: IntegrationCreate) -> Integration:
    try:
        urls.validate_public_url(payload.url)
    except urls.UnsafeUrl as exc:
        raise BadRequest(str(exc))
    data = payload.model_dump()
    data["secret"] = secrets.token_hex(32)
    data["last_status"] = None
    obj = integrations.create(db, user.org_id, data)
    audit.record(db, user, "create", "integration", obj.id)
    return obj


def update_integration(db: Session, user: User, item_id: int, payload: IntegrationUpdate) -> Integration:
    obj = integrations.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("integration")
    data = payload.model_dump(exclude_unset=True)
    if "url" in data:
        try:
            urls.validate_public_url(data["url"])
        except urls.UnsafeUrl as exc:
            raise BadRequest(str(exc))
    apply_updates(obj, data)
    audit.record(db, user, "update", "integration", obj.id, {"fields": sorted(data)})
    return obj


def delete_integration(db: Session, user: User, item_id: int) -> None:
    obj = integrations.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("integration")
    integrations.delete(db, obj)
    audit.record(db, user, "delete", "integration", item_id)


def deliver(integration: Integration, event: str, payload: dict) -> int:
    body = json.dumps({"event": event, "data": payload}, default=str).encode()
    timestamp = int(time.time())
    response = urls.fetch_public(integration.url, method="POST", data=body, timeout=10, headers={
        "Content-Type": "application/json",
        "X-Fdesk-Timestamp": str(timestamp),
        "X-Fdesk-Signature": sign(integration.secret, body, timestamp),
    })
    return response.status_code


def send_test(db: Session, user: User, item_id: int) -> int:
    obj = integrations.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("integration")
    try:
        obj.last_status = deliver(obj, "test", {"message": "Test delivery from Facility Desk"})
    except urls.UnsafeUrl as exc:
        raise BadRequest(str(exc))
    return obj.last_status


def active_for_event(db: Session, org_id: int, event: str) -> list[Integration]:
    rows = db.scalars(select(Integration).where(Integration.org_id == org_id, Integration.active.is_(True))).all()
    return [r for r in rows if event in (r.events or [])]
