# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class EnergyBillCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int = Field(gt=0)
    supplier: str = Field(min_length=1, max_length=200)
    kind: Literal['electricity', 'gas', 'water', 'district_heat']
    period_start: date
    period_end: date
    consumption: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    amount: Decimal = Field(ge=0, max_digits=12, decimal_places=2)


class EnergyBillUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    supplier: str | None = Field(min_length=1, max_length=200, default=None)
    kind: Literal['electricity', 'gas', 'water', 'district_heat'] | None = None
    period_start: date | None = None
    period_end: date | None = None
    consumption: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    amount: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)


class EnergyBillOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    building_id: int
    supplier: str
    kind: str
    period_start: date
    period_end: date
    consumption: Decimal
    amount: Decimal
    created_at: datetime
    updated_at: datetime
