# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class MoveEventCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    unit_id: int = Field(gt=0)
    tenant_id: int = Field(gt=0)
    kind: Literal['move_in', 'move_out']
    scheduled_for: date
    elevator_reserved: bool = False
    deposit_returned: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    notes: str | None = Field(max_length=5000, default=None)


class MoveEventUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    unit_id: int | None = Field(gt=0, default=None)
    tenant_id: int | None = Field(gt=0, default=None)
    kind: Literal['move_in', 'move_out'] | None = None
    scheduled_for: date | None = None
    elevator_reserved: bool | None = None
    deposit_returned: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    notes: str | None = Field(max_length=5000, default=None)


class MoveEventOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    unit_id: int
    tenant_id: int
    kind: str
    scheduled_for: date
    elevator_reserved: bool
    deposit_returned: Decimal | None
    notes: str | None
    created_at: datetime
    updated_at: datetime
