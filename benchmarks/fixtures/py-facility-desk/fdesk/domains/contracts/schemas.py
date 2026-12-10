# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ContractCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    vendor_id: int = Field(gt=0)
    building_id: int | None = Field(gt=0, default=None)
    title: str = Field(min_length=1, max_length=200)
    starts_on: date
    ends_on: date | None = None
    monthly_fee: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    auto_renew: bool = False


class ContractUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    vendor_id: int | None = Field(gt=0, default=None)
    building_id: int | None = Field(gt=0, default=None)
    title: str | None = Field(min_length=1, max_length=200, default=None)
    starts_on: date | None = None
    ends_on: date | None = None
    monthly_fee: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    auto_renew: bool | None = None


class ContractOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    vendor_id: int
    building_id: int | None
    title: str
    starts_on: date
    ends_on: date | None
    monthly_fee: Decimal
    auto_renew: bool
    created_at: datetime
    updated_at: datetime
