# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.incidents.repository import incidents as incidents_repo
from fdesk.domains.users.models import User

from .models import InsuranceClaim
from .repository import claims
from .schemas import InsuranceClaimCreate, InsuranceClaimUpdate


def create_claim(db: Session, user: User, payload: InsuranceClaimCreate) -> InsuranceClaim:
    data = payload.model_dump()
    if data.get("incident_id") is not None and incidents_repo.get_for_org(db, user.org_id, data["incident_id"]) is None:
        raise NotFound("incident")
    obj = claims.create(db, user.org_id, data)
    audit.record(db, user, "create", "claim", obj.id)
    return obj


def update_claim(db: Session, user: User, item_id: int, payload: InsuranceClaimUpdate) -> InsuranceClaim:
    obj = claims.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("claim")
    data = payload.model_dump(exclude_unset=True)
    if data.get("incident_id") is not None and incidents_repo.get_for_org(db, user.org_id, data["incident_id"]) is None:
        raise NotFound("incident")
    apply_updates(obj, data)
    audit.record(db, user, "update", "claim", obj.id, {"fields": sorted(data)})
    return obj


def delete_claim(db: Session, user: User, item_id: int) -> None:
    obj = claims.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("claim")
    claims.delete(db, obj)
    audit.record(db, user, "delete", "claim", item_id)
