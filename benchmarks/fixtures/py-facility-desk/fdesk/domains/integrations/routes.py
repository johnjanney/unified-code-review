# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from . import service
from .repository import integrations
from .schemas import IntegrationCreate, IntegrationOut, IntegrationUpdate

router = APIRouter(prefix="/integrations", tags=["integrations"])


@router.get("", response_model=Page)
def list_integrations(params: PageParams = Depends(), db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    page = integrations.list_for_org(db, user.org_id, params)
    page.items = [IntegrationOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=IntegrationOut)
def get_integration(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    obj = integrations.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("integration")
    return obj


@router.post("", response_model=IntegrationOut, status_code=status.HTTP_201_CREATED)
def create_integration(payload: IntegrationCreate, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    return service.create_integration(db, user, payload)


@router.patch("/{item_id}", response_model=IntegrationOut)
def update_integration(item_id: int, payload: IntegrationUpdate, db: Session = Depends(get_db),
                       user: User = Depends(require_role("admin"))):
    return service.update_integration(db, user, item_id, payload)


@router.post("/{item_id}/test")
def test_integration(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    return {"status": service.send_test(db, user, item_id)}


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_integration(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_integration(db, user, item_id)
