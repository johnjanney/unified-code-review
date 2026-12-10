# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class PermitCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int = Field(gt=0)
    work_order_id: int | None = Field(gt=0, default=None)
    authority: str = Field(min_length=1, max_length=200)
    number: str | None = Field(min_length=1, max_length=80, default=None)
    applied_on: date
    granted_on: date | None = None
    expires_on: date | None = None


class PermitUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    work_order_id: int | None = Field(gt=0, default=None)
    authority: str | None = Field(min_length=1, max_length=200, default=None)
    number: str | None = Field(min_length=1, max_length=80, default=None)
    applied_on: date | None = None
    granted_on: date | None = None
    expires_on: date | None = None


class PermitOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    building_id: int
    work_order_id: int | None
    authority: str
    number: str | None
    applied_on: date
    granted_on: date | None
    expires_on: date | None
    created_at: datetime
    updated_at: datetime
