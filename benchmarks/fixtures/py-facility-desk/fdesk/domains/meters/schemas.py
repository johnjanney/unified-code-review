# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class MeterReadingCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    unit_id: int = Field(gt=0)
    kind: Literal['electricity', 'gas', 'water', 'heat']
    reading: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    read_on: date


class MeterReadingUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    unit_id: int | None = Field(gt=0, default=None)
    kind: Literal['electricity', 'gas', 'water', 'heat'] | None = None
    reading: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    read_on: date | None = None


class MeterReadingOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    unit_id: int
    kind: str
    reading: Decimal
    read_on: date
    read_by: int
    created_at: datetime
    updated_at: datetime
