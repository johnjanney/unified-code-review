# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import UploadFile
from sqlalchemy.orm import Session

from fdesk.config import settings
from fdesk.core import audit, storage
from fdesk.core.errors import BadRequest, NotFound
from fdesk.domains.inspections.repository import inspections as inspections_repo
from fdesk.domains.users.models import User
from fdesk.domains.work_orders.repository import work_orders as work_orders_repo

from .models import Attachment
from .repository import attachments

ALLOWED_TYPES = {"image/jpeg", "image/png", "image/heic", "application/pdf", "text/plain"}


def upload(db: Session, user: User, file: UploadFile, work_order_id: int | None, inspection_id: int | None) -> Attachment:
    if (work_order_id is None) == (inspection_id is None):
        raise BadRequest("Attach the file to exactly one work order or inspection")
    if work_order_id is not None and work_orders_repo.get_for_org(db, user.org_id, work_order_id) is None:
        raise NotFound("work order")
    if inspection_id is not None and inspections_repo.get_for_org(db, user.org_id, inspection_id) is None:
        raise NotFound("inspection")
    if file.content_type not in ALLOWED_TYPES:
        raise BadRequest("Unsupported file type")
    data = file.file.read(settings.max_upload_bytes + 1)
    if len(data) > settings.max_upload_bytes:
        raise BadRequest("File too large")
    key = storage.save(user.org_id, file.filename or "upload", data)
    obj = attachments.create(db, user.org_id, {
        "work_order_id": work_order_id,
        "inspection_id": inspection_id,
        "filename": (file.filename or "upload")[:255],
        "content_type": file.content_type,
        "size": len(data),
        "storage_key": key,
        "uploaded_by": user.id,
    })
    audit.record(db, user, "create", "attachment", obj.id)
    return obj


def remove(db: Session, user: User, attachment_id: int) -> None:
    obj = attachments.get_for_org(db, user.org_id, attachment_id)
    if obj is None:
        raise NotFound("attachment")
    storage.remove(obj.storage_key)
    attachments.delete(db, obj)
    audit.record(db, user, "delete", "attachment", attachment_id)
