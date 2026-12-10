# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ScheduleCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    asset_id: int = Field(gt=0)
    title: str = Field(min_length=1, max_length=200)
    every_days: int = Field(ge=0, le=1_000_000)
    next_due: date
    checklist: str | None = Field(max_length=5000, default=None)
    active: bool = False


class ScheduleUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    asset_id: int | None = Field(gt=0, default=None)
    title: str | None = Field(min_length=1, max_length=200, default=None)
    every_days: int | None = Field(ge=0, le=1_000_000, default=None)
    next_due: date | None = None
    checklist: str | None = Field(max_length=5000, default=None)
    active: bool | None = None


class ScheduleOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    asset_id: int
    title: str
    every_days: int
    next_due: date
    checklist: str | None
    active: bool
    created_at: datetime
    updated_at: datetime
