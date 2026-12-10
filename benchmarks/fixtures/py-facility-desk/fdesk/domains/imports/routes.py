# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, File, Form, UploadFile, status
from sqlalchemy.orm import Session

from fdesk.config import settings
from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import BadRequest, NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from . import service
from .repository import imports
from .schemas import ImportFromUrl, ImportJobOut

router = APIRouter(prefix="/imports", tags=["imports"])


@router.get("", response_model=Page)
def list_imports(params: PageParams = Depends(), db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = imports.list_for_org(db, user.org_id, params)
    page.items = [ImportJobOut.model_validate(x) for x in page.items]
    return page


@router.get("/{item_id}", response_model=ImportJobOut)
def get_import(item_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    job = imports.get_for_org(db, user.org_id, item_id)
    if job is None:
        raise NotFound("import")
    return job


@router.post("", response_model=ImportJobOut, status_code=status.HTTP_201_CREATED)
def upload_import(entity: str = Form(..., pattern="^(buildings|units|tenants|assets|vendors)$"),
                  file: UploadFile = File(...), mapping: UploadFile | None = File(None),
                  db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    data = file.file.read(settings.max_upload_bytes + 1)
    if len(data) > settings.max_upload_bytes:
        raise BadRequest("File too large")
    mapping_bytes = mapping.file.read(64 * 1024) if mapping is not None else None
    return service.import_upload(db, user, entity, data, mapping_bytes, file.filename or "upload.csv")


@router.post("/from-url", response_model=ImportJobOut, status_code=status.HTTP_201_CREATED)
def import_from_url(payload: ImportFromUrl, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.import_from_url(db, user, payload.entity, str(payload.url), payload.mapping)
