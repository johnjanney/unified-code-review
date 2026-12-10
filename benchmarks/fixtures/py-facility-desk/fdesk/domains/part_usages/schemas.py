# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class PartUsageCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    part_id: int = Field(gt=0)
    work_order_id: int = Field(gt=0)
    quantity: int = Field(ge=0, le=1_000_000)


class PartUsageUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    part_id: int | None = Field(gt=0, default=None)
    work_order_id: int | None = Field(gt=0, default=None)
    quantity: int | None = Field(ge=0, le=1_000_000, default=None)


class PartUsageOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    part_id: int
    work_order_id: int
    quantity: int
    used_by: int
    created_at: datetime
    updated_at: datetime
