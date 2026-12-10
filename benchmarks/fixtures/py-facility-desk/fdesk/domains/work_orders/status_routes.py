# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from typing import Literal

from fastapi import APIRouter, Depends
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session

from fdesk.core.deps import get_db, require_role
from fdesk.domains.users.models import User

from .schemas import WorkOrderOut
from .workflow import change_status

router = APIRouter(prefix="/work-orders", tags=["work-orders"])


class StatusChange(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: Literal["open", "assigned", "in_progress", "on_hold", "done", "cancelled"]
    assignee_id: int | None = None


@router.post("/{item_id}/status", response_model=WorkOrderOut)
def set_status(item_id: int, payload: StatusChange, db: Session = Depends(get_db), user: User = Depends(require_role("technician"))):
    return change_status(db, user, item_id, payload.status, payload.assignee_id)
