# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class AmenityCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int = Field(gt=0)
    name: str = Field(min_length=1, max_length=100)
    capacity: int = Field(ge=0, le=1_000_000)
    bookable: bool = False
    rules: str | None = Field(max_length=5000, default=None)


class AmenityUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    name: str | None = Field(min_length=1, max_length=100, default=None)
    capacity: int | None = Field(ge=0, le=1_000_000, default=None)
    bookable: bool | None = None
    rules: str | None = Field(max_length=5000, default=None)


class AmenityOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    building_id: int
    name: str
    capacity: int
    bookable: bool
    rules: str | None
    created_at: datetime
    updated_at: datetime
