# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ViolationCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    unit_id: int = Field(gt=0)
    rule: str = Field(min_length=1, max_length=200)
    observed_on: date
    fine: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    resolved: bool = False
    notes: str | None = Field(max_length=5000, default=None)


class ViolationUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    unit_id: int | None = Field(gt=0, default=None)
    rule: str | None = Field(min_length=1, max_length=200, default=None)
    observed_on: date | None = None
    fine: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    resolved: bool | None = None
    notes: str | None = Field(max_length=5000, default=None)


class ViolationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    unit_id: int
    rule: str
    observed_on: date
    fine: Decimal | None
    resolved: bool
    notes: str | None
    created_at: datetime
    updated_at: datetime
