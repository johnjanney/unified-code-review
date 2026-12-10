# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class VehicleCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    unit_id: int = Field(gt=0)
    plate: str = Field(min_length=1, max_length=20)
    make: str | None = Field(min_length=1, max_length=60, default=None)
    model: str | None = Field(min_length=1, max_length=60, default=None)
    color: str | None = Field(min_length=1, max_length=30, default=None)
    parking_space_id: int | None = Field(gt=0, default=None)


class VehicleUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    unit_id: int | None = Field(gt=0, default=None)
    plate: str | None = Field(min_length=1, max_length=20, default=None)
    make: str | None = Field(min_length=1, max_length=60, default=None)
    model: str | None = Field(min_length=1, max_length=60, default=None)
    color: str | None = Field(min_length=1, max_length=30, default=None)
    parking_space_id: int | None = Field(gt=0, default=None)


class VehicleOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    unit_id: int
    plate: str
    make: str | None
    model: str | None
    color: str | None
    parking_space_id: int | None
    created_at: datetime
    updated_at: datetime
