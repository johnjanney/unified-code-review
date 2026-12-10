# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class VisitorCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int = Field(gt=0)
    unit_id: int | None = Field(gt=0, default=None)
    name: str = Field(min_length=1, max_length=200)
    company: str | None = Field(min_length=1, max_length=200, default=None)
    expected_on: date
    checked_in: bool = False
    badge: str | None = Field(min_length=1, max_length=20, default=None)


class VisitorUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    unit_id: int | None = Field(gt=0, default=None)
    name: str | None = Field(min_length=1, max_length=200, default=None)
    company: str | None = Field(min_length=1, max_length=200, default=None)
    expected_on: date | None = None
    checked_in: bool | None = None
    badge: str | None = Field(min_length=1, max_length=20, default=None)


class VisitorOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    building_id: int
    unit_id: int | None
    name: str
    company: str | None
    expected_on: date
    checked_in: bool
    badge: str | None
    created_at: datetime
    updated_at: datetime
