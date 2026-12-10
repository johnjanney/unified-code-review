# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class LeaseCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    unit_id: int = Field(gt=0)
    tenant_id: int = Field(gt=0)
    starts_on: date
    ends_on: date | None = None
    monthly_rent: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    deposit: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    notice_days: int = Field(ge=0, le=1_000_000)


class LeaseUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    unit_id: int | None = Field(gt=0, default=None)
    tenant_id: int | None = Field(gt=0, default=None)
    starts_on: date | None = None
    ends_on: date | None = None
    monthly_rent: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    deposit: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    notice_days: int | None = Field(ge=0, le=1_000_000, default=None)


class LeaseOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    unit_id: int
    tenant_id: int
    starts_on: date
    ends_on: date | None
    monthly_rent: Decimal
    deposit: Decimal
    notice_days: int
    status: str
    created_at: datetime
    updated_at: datetime
