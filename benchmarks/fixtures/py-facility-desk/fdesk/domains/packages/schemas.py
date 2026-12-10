# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class PackageCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int = Field(gt=0)
    unit_id: int = Field(gt=0)
    carrier: str = Field(min_length=1, max_length=60)
    tracking: str | None = Field(min_length=1, max_length=80, default=None)
    received_on: date
    picked_up: bool = False
    shelf: str | None = Field(min_length=1, max_length=20, default=None)


class PackageUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    unit_id: int | None = Field(gt=0, default=None)
    carrier: str | None = Field(min_length=1, max_length=60, default=None)
    tracking: str | None = Field(min_length=1, max_length=80, default=None)
    received_on: date | None = None
    picked_up: bool | None = None
    shelf: str | None = Field(min_length=1, max_length=20, default=None)


class PackageOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    building_id: int
    unit_id: int
    carrier: str
    tracking: str | None
    received_on: date
    picked_up: bool
    shelf: str | None
    created_at: datetime
    updated_at: datetime
