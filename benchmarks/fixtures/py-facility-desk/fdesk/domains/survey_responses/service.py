# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.surveys.repository import surveys as surveys_repo
from fdesk.domains.units.repository import units as units_repo
from fdesk.domains.users.models import User

from .models import SurveyResponse
from .repository import survey_responses
from .schemas import SurveyResponseCreate, SurveyResponseUpdate


def create_survey_response(db: Session, user: User, payload: SurveyResponseCreate) -> SurveyResponse:
    data = payload.model_dump()
    if data.get("survey_id") is not None and surveys_repo.get_for_org(db, user.org_id, data["survey_id"]) is None:
        raise NotFound("survey")
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    obj = survey_responses.create(db, user.org_id, data)
    audit.record(db, user, "create", "survey_response", obj.id)
    return obj


def update_survey_response(db: Session, user: User, item_id: int, payload: SurveyResponseUpdate) -> SurveyResponse:
    obj = survey_responses.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("survey response")
    data = payload.model_dump(exclude_unset=True)
    if data.get("survey_id") is not None and surveys_repo.get_for_org(db, user.org_id, data["survey_id"]) is None:
        raise NotFound("survey")
    if data.get("unit_id") is not None and units_repo.get_for_org(db, user.org_id, data["unit_id"]) is None:
        raise NotFound("unit")
    apply_updates(obj, data)
    audit.record(db, user, "update", "survey_response", obj.id, {"fields": sorted(data)})
    return obj


def delete_survey_response(db: Session, user: User, item_id: int) -> None:
    obj = survey_responses.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("survey response")
    survey_responses.delete(db, obj)
    audit.record(db, user, "delete", "survey_response", item_id)
