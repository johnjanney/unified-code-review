# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.buildings.repository import buildings as buildings_repo
from fdesk.domains.units.repository import units as units_repo
from fdesk.domains.users.models import User

from .models import Incident
from .repository import incidents
from .schemas import IncidentCreate, IncidentUpdate


def create_incident(db: Session, user: User, payload: IncidentCreate) -> Incident:
    data = payload.model_dump()
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    data["reported_by"] = user.id
    obj = incidents.create(db, user.org_id, data)
    audit.record(db, user, "create", "incident", obj.id)
    return obj


def update_incident(db: Session, user: User, item_id: int, payload: IncidentUpdate) -> Incident:
    obj = incidents.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("incident")
    data = payload.model_dump(exclude_unset=True)
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    apply_updates(obj, data)
    audit.record(db, user, "update", "incident", obj.id, {"fields": sorted(data)})
    return obj


def delete_incident(db: Session, user: User, item_id: int) -> None:
    obj = incidents.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("incident")
    incidents.delete(db, obj)
    audit.record(db, user, "delete", "incident", item_id)
