# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.users.models import User

from .models import Survey
from .repository import surveys
from .schemas import SurveyCreate, SurveyUpdate


def create_survey(db: Session, user: User, payload: SurveyCreate) -> Survey:
    data = payload.model_dump()
    obj = surveys.create(db, user.org_id, data)
    audit.record(db, user, "create", "survey", obj.id)
    return obj


def update_survey(db: Session, user: User, item_id: int, payload: SurveyUpdate) -> Survey:
    obj = surveys.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("survey")
    data = payload.model_dump(exclude_unset=True)
    apply_updates(obj, data)
    audit.record(db, user, "update", "survey", obj.id, {"fields": sorted(data)})
    return obj


def delete_survey(db: Session, user: User, item_id: int) -> None:
    obj = surveys.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("survey")
    surveys.delete(db, obj)
    audit.record(db, user, "delete", "survey", item_id)
