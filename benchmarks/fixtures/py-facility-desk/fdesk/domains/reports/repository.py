# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy import text
from sqlalchemy.orm import Session

from fdesk.core.crud import Repository

from .models import SavedReport

reports = Repository(SavedReport)

ENTITY_TABLES = {
    "work_orders": "work_orders",
    "invoices": "invoices",
    "assets": "assets",
    "inspections": "inspections",
    "tenants": "tenants",
}

SORTABLE = {
    "work_orders": {"created_at", "due_at", "priority", "status", "title"},
    "invoices": {"created_at", "amount", "status", "number"},
    "assets": {"created_at", "kind", "installed_on", "warranty_until"},
    "inspections": {"created_at", "scheduled_for", "score", "status"},
    "tenants": {"created_at", "name", "lease_start", "lease_end"},
}


def order_clause(sort: str) -> str:
    """Turn "-field" into "field DESC"."""
    return f"{sort[1:]} DESC" if sort.startswith("-") else f"{sort} ASC"


def run_report(db: Session, org_id: int, entity: str, sort: str, limit: int = 500) -> list[dict]:
    table = ENTITY_TABLES[entity]
    sql = text(f"SELECT * FROM {table} WHERE org_id = :org_id ORDER BY {order_clause(sort)} LIMIT :limit")
    return [dict(row) for row in db.execute(sql, {"org_id": org_id, "limit": limit}).mappings().all()]
