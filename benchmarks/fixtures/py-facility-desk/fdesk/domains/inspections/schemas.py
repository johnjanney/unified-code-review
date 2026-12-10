# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class InspectionCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int = Field(gt=0)
    inspector_id: int = Field(gt=0)
    scheduled_for: date
    score: int | None = Field(ge=0, le=1_000_000, default=None)
    findings: str | None = Field(max_length=5000, default=None)


class InspectionUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    inspector_id: int | None = Field(gt=0, default=None)
    scheduled_for: date | None = None
    score: int | None = Field(ge=0, le=1_000_000, default=None)
    findings: str | None = Field(max_length=5000, default=None)


class InspectionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    building_id: int
    inspector_id: int
    scheduled_for: date
    status: str
    score: int | None
    findings: str | None
    created_at: datetime
    updated_at: datetime
