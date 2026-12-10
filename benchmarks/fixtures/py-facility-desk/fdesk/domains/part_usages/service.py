# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.parts.repository import parts as parts_repo
from fdesk.domains.work_orders.repository import work_orders as work_orders_repo
from fdesk.domains.users.models import User

from .models import PartUsage
from .repository import part_usages
from .schemas import PartUsageCreate, PartUsageUpdate


def create_part_usage(db: Session, user: User, payload: PartUsageCreate) -> PartUsage:
    data = payload.model_dump()
    if data.get("part_id") is not None and parts_repo.get_for_org(db, user.org_id, data["part_id"]) is None:
        raise NotFound("part")
    if data.get("work_order_id") is not None and work_orders_repo.get_for_org(db, user.org_id, data["work_order_id"]) is None:
        raise NotFound("work order")
    data["used_by"] = user.id
    obj = part_usages.create(db, user.org_id, data)
    audit.record(db, user, "create", "part_usage", obj.id)
    return obj


def update_part_usage(db: Session, user: User, item_id: int, payload: PartUsageUpdate) -> PartUsage:
    obj = part_usages.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("part usage")
    data = payload.model_dump(exclude_unset=True)
    if data.get("part_id") is not None and parts_repo.get_for_org(db, user.org_id, data["part_id"]) is None:
        raise NotFound("part")
    if data.get("work_order_id") is not None and work_orders_repo.get_for_org(db, user.org_id, data["work_order_id"]) is None:
        raise NotFound("work order")
    apply_updates(obj, data)
    audit.record(db, user, "update", "part_usage", obj.id, {"fields": sorted(data)})
    return obj


def delete_part_usage(db: Session, user: User, item_id: int) -> None:
    obj = part_usages.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("part usage")
    part_usages.delete(db, obj)
    audit.record(db, user, "delete", "part_usage", item_id)
