# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class BookingCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    amenity_id: int = Field(gt=0)
    unit_id: int = Field(gt=0)
    starts_at: datetime
    ends_at: datetime
    guests: int = Field(ge=0, le=1_000_000)
    cancelled: bool = False


class BookingUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    amenity_id: int | None = Field(gt=0, default=None)
    unit_id: int | None = Field(gt=0, default=None)
    starts_at: datetime | None = None
    ends_at: datetime | None = None
    guests: int | None = Field(ge=0, le=1_000_000, default=None)
    cancelled: bool | None = None


class BookingOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    amenity_id: int
    unit_id: int
    starts_at: datetime
    ends_at: datetime
    guests: int
    cancelled: bool
    created_at: datetime
    updated_at: datetime
