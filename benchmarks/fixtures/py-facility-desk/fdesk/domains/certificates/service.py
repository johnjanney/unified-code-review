# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.assets.repository import assets as assets_repo
from fdesk.domains.buildings.repository import buildings as buildings_repo
from fdesk.domains.users.models import User

from .models import Certificate
from .repository import certificates
from .schemas import CertificateCreate, CertificateUpdate


def create_certificate(db: Session, user: User, payload: CertificateCreate) -> Certificate:
    data = payload.model_dump()
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("asset_id") is not None and assets_repo.get_for_org(db, user.org_id, data["asset_id"]) is None:
        raise NotFound("asset")
    obj = certificates.create(db, user.org_id, data)
    audit.record(db, user, "create", "certificate", obj.id)
    return obj


def update_certificate(db: Session, user: User, item_id: int, payload: CertificateUpdate) -> Certificate:
    obj = certificates.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("certificate")
    data = payload.model_dump(exclude_unset=True)
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("asset_id") is not None and assets_repo.get_for_org(db, user.org_id, data["asset_id"]) is None:
        raise NotFound("asset")
    apply_updates(obj, data)
    audit.record(db, user, "update", "certificate", obj.id, {"fields": sorted(data)})
    return obj


def delete_certificate(db: Session, user: User, item_id: int) -> None:
    obj = certificates.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("certificate")
    certificates.delete(db, obj)
    audit.record(db, user, "delete", "certificate", item_id)
