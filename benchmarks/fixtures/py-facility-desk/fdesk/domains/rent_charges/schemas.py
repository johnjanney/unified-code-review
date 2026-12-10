# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class RentChargeCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    lease_id: int = Field(gt=0)
    period: str = Field(min_length=1, max_length=7)
    amount: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    due_on: date
    paid: bool = False
    paid_on: date | None = None


class RentChargeUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    lease_id: int | None = Field(gt=0, default=None)
    period: str | None = Field(min_length=1, max_length=7, default=None)
    amount: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    due_on: date | None = None
    paid: bool | None = None
    paid_on: date | None = None


class RentChargeOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    lease_id: int
    period: str
    amount: Decimal
    due_on: date
    paid: bool
    paid_on: date | None
    created_at: datetime
    updated_at: datetime
