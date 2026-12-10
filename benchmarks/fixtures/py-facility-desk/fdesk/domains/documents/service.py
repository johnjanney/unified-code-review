# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.attachments.repository import attachments as attachments_repo
from fdesk.domains.buildings.repository import buildings as buildings_repo
from fdesk.domains.users.models import User

from .models import DocumentRecord
from .repository import documents
from .schemas import DocumentRecordCreate, DocumentRecordUpdate


def create_document(db: Session, user: User, payload: DocumentRecordCreate) -> DocumentRecord:
    data = payload.model_dump()
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("attachment_id") is not None and attachments_repo.get_for_org(db, user.org_id, data["attachment_id"]) is None:
        raise NotFound("attachment")
    obj = documents.create(db, user.org_id, data)
    audit.record(db, user, "create", "document", obj.id)
    return obj


def update_document(db: Session, user: User, item_id: int, payload: DocumentRecordUpdate) -> DocumentRecord:
    obj = documents.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("document")
    data = payload.model_dump(exclude_unset=True)
    if data.get("building_id") is not None and buildings_repo.get_for_org(db, user.org_id, data["building_id"]) is None:
        raise NotFound("building")
    if data.get("attachment_id") is not None and attachments_repo.get_for_org(db, user.org_id, data["attachment_id"]) is None:
        raise NotFound("attachment")
    apply_updates(obj, data)
    audit.record(db, user, "update", "document", obj.id, {"fields": sorted(data)})
    return obj


def delete_document(db: Session, user: User, item_id: int) -> None:
    obj = documents.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("document")
    documents.delete(db, obj)
    audit.record(db, user, "delete", "document", item_id)
