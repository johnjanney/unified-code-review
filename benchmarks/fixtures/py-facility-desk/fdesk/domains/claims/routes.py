# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import claims
from .schemas import InsuranceClaimOut, InsuranceClaimCreate, InsuranceClaimUpdate
from . import service

router = APIRouter(prefix="/claims", tags=["claims"])


@router.get("", response_model=Page)
def list_claims(params: PageParams = Depends(), incident_id: int | None = None, status: str | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = claims.list_for_org(db, user.org_id, params, incident_id=incident_id, status=status)
    page.items = [InsuranceClaimOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=InsuranceClaimOut)
def get_claim(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = claims.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("claim")
    return obj


@router.post("", response_model=InsuranceClaimOut, status_code=status.HTTP_201_CREATED)
def create_claim(payload: InsuranceClaimCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_claim(db, user, payload)


@router.patch("/{item_id}", response_model=InsuranceClaimOut)
def update_claim(item_id: int, payload: InsuranceClaimUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_claim(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_claim(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_claim(db, user, item_id)
