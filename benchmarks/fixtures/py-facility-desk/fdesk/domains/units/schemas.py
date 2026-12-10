# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UnitCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int = Field(gt=0)
    label: str = Field(min_length=1, max_length=50)
    floor: int = Field(ge=0, le=1_000_000)
    area_m2: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    bedrooms: int | None = Field(ge=0, le=1_000_000, default=None)
    occupied: bool = False


class UnitUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    label: str | None = Field(min_length=1, max_length=50, default=None)
    floor: int | None = Field(ge=0, le=1_000_000, default=None)
    area_m2: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    bedrooms: int | None = Field(ge=0, le=1_000_000, default=None)
    occupied: bool | None = None


class UnitOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    building_id: int
    label: str
    floor: int
    area_m2: Decimal
    bedrooms: int | None
    occupied: bool
    created_at: datetime
    updated_at: datetime
