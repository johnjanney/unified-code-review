# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ParkingSpaceCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int = Field(gt=0)
    label: str = Field(min_length=1, max_length=20)
    level: str | None = Field(min_length=1, max_length=20, default=None)
    ev_charger: bool = False
    assigned_unit_id: int | None = Field(gt=0, default=None)
    monthly_fee: Decimal = Field(ge=0, max_digits=12, decimal_places=2)


class ParkingSpaceUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    label: str | None = Field(min_length=1, max_length=20, default=None)
    level: str | None = Field(min_length=1, max_length=20, default=None)
    ev_charger: bool | None = None
    assigned_unit_id: int | None = Field(gt=0, default=None)
    monthly_fee: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)


class ParkingSpaceOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    building_id: int
    label: str
    level: str | None
    ev_charger: bool
    assigned_unit_id: int | None
    monthly_fee: Decimal
    created_at: datetime
    updated_at: datetime
