# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, Query, status
from fastapi.responses import Response
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.errors import NotFound
from fdesk.core.pagination import Page, PageParams
from fdesk.domains.users.models import User

from . import service
from .repository import reports
from .schemas import SavedReportCreate, SavedReportOut, SavedReportUpdate

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("", response_model=Page)
def list_reports(params: PageParams = Depends(), db: Session = Depends(get_db), user: User = Depends(current_user)):
    page = reports.list_for_org(db, user.org_id, params)
    page.items = [SavedReportOut.model_validate(x) for x in page.items]
    return page


@router.get("/preview")
def preview(entity: str = Query(..., pattern="^(work_orders|invoices|assets|inspections|tenants)$"),
            sort: str = "-created_at", limit: int = Query(50, ge=1, le=500),
            db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.preview(db, user, entity, sort, limit)


@router.get("/{item_id}/csv")
def download_csv(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    report = reports.get_for_org(db, user.org_id, item_id)
    if report is None:
        raise NotFound("report")
    rows = service.preview(db, user, report.entity, report.sort, 5000)
    body = service.to_csv(rows, report.columns or sorted(rows[0]) if rows else report.columns)
    return Response(body, media_type="text/csv", headers={"Content-Disposition": f'attachment; filename="report-{report.id}.csv"'})


@router.post("", response_model=SavedReportOut, status_code=status.HTTP_201_CREATED)
def create_report(payload: SavedReportCreate, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    return service.create_report(db, user, payload)


@router.patch("/{item_id}", response_model=SavedReportOut)
def update_report(item_id: int, payload: SavedReportUpdate, db: Session = Depends(get_db),
                  user: User = Depends(require_role("manager"))):
    return service.update_report(db, user, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_report(item_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("manager"))):
    report = reports.get_for_org(db, user.org_id, item_id)
    if report is None:
        raise NotFound("report")
    reports.delete(db, report)
