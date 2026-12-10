# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import surveys
from .schemas import SurveyOut, SurveyCreate, SurveyUpdate
from . import service

router = APIRouter(prefix="/surveys", tags=["surveys"])


@router.get("", response_model=Page)
def list_surveys(params: PageParams = Depends(), db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = surveys.list_for_org(db, user.org_id, params)
    page.items = [SurveyOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=SurveyOut)
def get_survey(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = surveys.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("survey")
    return obj


@router.post("", response_model=SurveyOut, status_code=status.HTTP_201_CREATED)
def create_survey(payload: SurveyCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_survey(db, user, payload)


@router.patch("/{item_id}", response_model=SurveyOut)
def update_survey(item_id: int, payload: SurveyUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_survey(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_survey(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_survey(db, user, item_id)
