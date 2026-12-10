# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from .repository import certificates
from .schemas import CertificateOut, CertificateCreate, CertificateUpdate
from . import service

router = APIRouter(prefix="/certificates", tags=["certificates"])


@router.get("", response_model=Page)
def list_certificates(params: PageParams = Depends(), building_id: int | None = None, kind: str | None = None, db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = certificates.list_for_org(db, user.org_id, params, building_id=building_id, kind=kind)
    page.items = [CertificateOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=CertificateOut)
def get_certificate(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = certificates.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("certificate")
    return obj


@router.post("", response_model=CertificateOut, status_code=status.HTTP_201_CREATED)
def create_certificate(payload: CertificateCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_certificate(db, user, payload)


@router.patch("/{item_id}", response_model=CertificateOut)
def update_certificate(item_id: int, payload: CertificateUpdate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.update_certificate(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_certificate(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin"))):
    service.delete_certificate(db, user, item_id)
