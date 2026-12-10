# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class IncidentCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int = Field(gt=0)
    unit_id: int | None = Field(gt=0, default=None)
    occurred_at: datetime
    kind: Literal['injury', 'damage', 'theft', 'noise', 'leak', 'fire', 'other']
    summary: str = Field(max_length=5000)
    police_report: str | None = Field(min_length=1, max_length=60, default=None)


class IncidentUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    unit_id: int | None = Field(gt=0, default=None)
    occurred_at: datetime | None = None
    kind: Literal['injury', 'damage', 'theft', 'noise', 'leak', 'fire', 'other'] | None = None
    summary: str | None = Field(max_length=5000, default=None)
    police_report: str | None = Field(min_length=1, max_length=60, default=None)


class IncidentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    building_id: int
    unit_id: int | None
    occurred_at: datetime
    kind: str
    summary: str
    reported_by: int
    police_report: str | None
    created_at: datetime
    updated_at: datetime
