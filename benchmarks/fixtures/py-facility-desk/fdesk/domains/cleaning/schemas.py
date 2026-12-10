# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class CleaningTaskCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int = Field(gt=0)
    area: str = Field(min_length=1, max_length=100)
    frequency: Literal['daily', 'weekly', 'monthly']
    vendor_id: int | None = Field(gt=0, default=None)
    last_done_on: date | None = None


class CleaningTaskUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    area: str | None = Field(min_length=1, max_length=100, default=None)
    frequency: Literal['daily', 'weekly', 'monthly'] | None = None
    vendor_id: int | None = Field(gt=0, default=None)
    last_done_on: date | None = None


class CleaningTaskOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    building_id: int
    area: str
    frequency: str
    vendor_id: int | None
    last_done_on: date | None
    created_at: datetime
    updated_at: datetime
