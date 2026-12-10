# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import org_settings
from .schemas import OrgSettingOut, OrgSettingCreate, OrgSettingUpdate
from . import service

router = APIRouter(prefix="/org-settings", tags=["org-settings"])


@router.get("", response_model=Page)
def list_org_settings(params: PageParams = Depends(), db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = org_settings.list_for_org(db, user.org_id, params)
    page.items = [OrgSettingOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=OrgSettingOut)
def get_org_setting(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = org_settings.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("org setting")
    return obj


@router.post("", response_model=OrgSettingOut, status_code=status.HTTP_201_CREATED)
def create_org_setting(payload: OrgSettingCreate, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    return service.create_org_setting(db, user, payload)


@router.patch("/{item_id}", response_model=OrgSettingOut)
def update_org_setting(item_id: int, payload: OrgSettingUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    return service.update_org_setting(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_org_setting(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_org_setting(db, user, item_id)
