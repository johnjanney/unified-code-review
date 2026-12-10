# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import csv
import io

from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import BadRequest, NotFound
from fdesk.domains.users.models import User

from .models import SavedReport
from .repository import SORTABLE, reports, run_report
from .schemas import SavedReportCreate, SavedReportUpdate


def check_sort(entity: str, sort: str) -> str:
    if sort.lstrip("-") not in SORTABLE[entity]:
        raise BadRequest(f"Cannot sort {entity} by {sort.lstrip('-')}")
    return sort


def create_report(db: Session, user: User, payload: SavedReportCreate) -> SavedReport:
    data = payload.model_dump()
    data["owner_id"] = user.id
    data["last_sent_at"] = None
    obj = reports.create(db, user.org_id, data)
    audit.record(db, user, "create", "report", obj.id)
    return obj


def update_report(db: Session, user: User, item_id: int, payload: SavedReportUpdate) -> SavedReport:
    obj = reports.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("report")
    data = payload.model_dump(exclude_unset=True)
    apply_updates(obj, data)
    audit.record(db, user, "update", "report", obj.id, {"fields": sorted(data)})
    return obj


def to_csv(rows: list[dict], columns: list[str]) -> bytes:
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(columns)
    for row in rows:
        cells = []
        for name in columns:
            value = "" if row.get(name) is None else str(row.get(name))
            cells.append("'" + value if value[:1] in ("=", "+", "-", "@") else value)
        writer.writerow(cells)
    return out.getvalue().encode()


def preview(db: Session, user: User, entity: str, sort: str, limit: int) -> list[dict]:
    return run_report(db, user.org_id, entity, check_sort(entity, sort), limit)
