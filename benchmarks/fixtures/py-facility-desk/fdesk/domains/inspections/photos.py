# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Bulk import of inspection photos from a zip archive taken on the inspector's tablet."""
import os
import zipfile
from io import BytesIO

from fastapi import UploadFile
from sqlalchemy.orm import Session

from fdesk.config import settings
from fdesk.core import audit, storage
from fdesk.core.errors import BadRequest, NotFound
from fdesk.domains.attachments.repository import attachments
from fdesk.domains.users.models import User

from .repository import inspections

PHOTO_SUFFIXES = {".jpg", ".jpeg", ".png", ".heic"}
MAX_MEMBERS = 500


def import_photo_archive(db: Session, user: User, inspection_id: int, archive: UploadFile) -> int:
    inspection = inspections.get_for_org(db, user.org_id, inspection_id)
    if inspection is None:
        raise NotFound("inspection")
    data = archive.file.read(settings.max_upload_bytes + 1)
    if len(data) > settings.max_upload_bytes:
        raise BadRequest("Archive too large")
    try:
        bundle = zipfile.ZipFile(BytesIO(data))
    except zipfile.BadZipFile:
        raise BadRequest("Not a zip archive")
    members = [m for m in bundle.infolist() if not m.is_dir()]
    if len(members) > MAX_MEMBERS:
        raise BadRequest("Too many files in the archive")
    if sum(m.file_size for m in members) > 10 * settings.max_upload_bytes:
        raise BadRequest("Archive expands too large")

    target = os.path.join(storage.ROOT, str(user.org_id), "inspections", str(inspection.id))
    os.makedirs(target, exist_ok=True)
    imported = 0
    for member in members:
        suffix = os.path.splitext(member.filename)[1].lower()
        if suffix not in PHOTO_SUFFIXES:
            continue
        path = os.path.join(target, member.filename)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with bundle.open(member) as src, open(path, "wb") as dst:
            dst.write(src.read())
        key = os.path.relpath(path, storage.ROOT)
        attachments.create(db, user.org_id, {
            "work_order_id": None,
            "inspection_id": inspection.id,
            "filename": os.path.basename(member.filename)[:255],
            "content_type": "image/jpeg" if suffix in {".jpg", ".jpeg"} else f"image/{suffix[1:]}",
            "size": member.file_size,
            "storage_key": key,
            "uploaded_by": user.id,
        })
        imported += 1
    audit.record(db, user, "import_photos", "inspection", inspection.id, {"count": imported})
    return imported
