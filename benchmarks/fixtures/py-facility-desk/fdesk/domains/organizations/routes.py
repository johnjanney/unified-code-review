# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.deps import current_user, get_db, require_role
from fdesk.domains.users.models import User

from .models import Organization
from .schemas import OrganizationOut, OrganizationUpdate

router = APIRouter(prefix="/organization", tags=["organization"])


@router.get("", response_model=OrganizationOut)
def get_organization(db: Session = Depends(get_db), user: User = Depends(current_user)):
    return db.get(Organization, user.org_id)


@router.patch("", response_model=OrganizationOut)
def rename_organization(payload: OrganizationUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    org = db.get(Organization, user.org_id)
    org.name = payload.name
    audit.record(db, user, "update", "organization", org.id, {"fields": ["name"]})
    return org
