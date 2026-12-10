# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import survey_responses
from .schemas import SurveyResponseOut, SurveyResponseCreate, SurveyResponseUpdate
from . import service

router = APIRouter(prefix="/survey-responses", tags=["survey-responses"])


@router.get("", response_model=Page)
def list_survey_responses(params: PageParams = Depends(), survey_id: int | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = survey_responses.list_for_org(db, user.org_id, params, survey_id=survey_id)
    page.items = [SurveyResponseOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=SurveyResponseOut)
def get_survey_response(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = survey_responses.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("survey response")
    return obj


@router.post("", response_model=SurveyResponseOut, status_code=status.HTTP_201_CREATED)
def create_survey_response(payload: SurveyResponseCreate, db: Session = Depends(get_db), user: User = Depends(require_role("viewer"))):
    return service.create_survey_response(db, user, payload)


@router.patch("/{item_id}", response_model=SurveyResponseOut)
def update_survey_response(item_id: int, payload: SurveyResponseUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("viewer"))):
    return service.update_survey_response(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_survey_response(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_survey_response(db, user, item_id)
