# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session

from fdesk.core.deps import get_db, require_role
from fdesk.domains.users.models import User

from .photos import import_photo_archive

router = APIRouter(prefix="/inspections", tags=["inspections"])


@router.post("/{item_id}/photos")
def upload_photo_archive(item_id: int, archive: UploadFile = File(...), db: Session = Depends(get_db),
                         user: User = Depends(require_role("technician"))):
    return {"imported": import_photo_archive(db, user, item_id, archive)}
