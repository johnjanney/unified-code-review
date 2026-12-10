# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""A small repository helper shared by every domain."""
from typing import Any, Generic, TypeVar

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from fdesk.core.pagination import Page, PageParams

T = TypeVar("T")


class Repository(Generic[T]):
    def __init__(self, model: type[T]):
        self.model = model

    def get(self, db: Session, item_id: int) -> T | None:
        """Fetch by primary key without a tenant check. For jobs and internal use only."""
        return db.get(self.model, item_id)

    def get_for_org(self, db: Session, org_id: int, item_id: int) -> T | None:
        obj = db.get(self.model, item_id)
        if obj is None or getattr(obj, "org_id", None) != org_id:
            return None
        return obj

    def list_for_org(self, db: Session, org_id: int, params: PageParams, **filters: Any) -> Page:
        stmt = select(self.model).where(self.model.org_id == org_id)
        for name, value in filters.items():
            if value is not None:
                stmt = stmt.where(getattr(self.model, name) == value)
        total = db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
        rows = db.scalars(stmt.order_by(self.model.id.desc()).limit(params.limit).offset(params.offset)).all()
        return Page(items=list(rows), total=total, limit=params.limit, offset=params.offset)

    def create(self, db: Session, org_id: int, data: dict[str, Any]) -> T:
        obj = self.model(org_id=org_id, **data)
        db.add(obj)
        db.flush()
        return obj

    def delete(self, db: Session, obj: T) -> None:
        db.delete(obj)
        db.flush()


def apply_updates(obj: Any, data: dict[str, Any]) -> Any:
    """Copy validated fields onto a model instance."""
    for name, value in data.items():
        setattr(obj, name, value)
    return obj
