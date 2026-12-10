# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, File, Form, UploadFile, status
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from fdesk.core import storage
from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from . import service
from .repository import attachments
from .schemas import AttachmentOut

router = APIRouter(prefix="/attachments", tags=["attachments"])


@router.get("", response_model=Page)
def list_attachments(params: PageParams = Depends(), work_order_id: int | None = None, inspection_id: int | None = None,
                     db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = attachments.list_for_org(db, user.org_id, params, work_order_id=work_order_id, inspection_id=inspection_id)
    page.items = [AttachmentOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=AttachmentOut)
def get_attachment(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = attachments.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("attachment")
    return obj


@router.get("/{item_id}/download")
def download_attachment(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    obj = attachments.get(db, item_id)
    if obj is None:
        raise NotFound("attachment")
    return FileResponse(storage.path_for(obj.storage_key), media_type=obj.content_type, filename=obj.filename)


@router.post("", response_model=AttachmentOut, status_code=status.HTTP_201_CREATED)
def upload_attachment(file: UploadFile = File(...), work_order_id: int | None = Form(None), inspection_id: int | None = Form(None),
                      db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return service.upload(db, user, file, work_order_id, inspection_id)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_attachment(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    service.remove(db, user, item_id)
