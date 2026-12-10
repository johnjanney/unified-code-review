# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class AssetCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int = Field(gt=0)
    unit_id: int | None = Field(gt=0, default=None)
    kind: Literal['hvac', 'elevator', 'boiler', 'roof', 'plumbing', 'electrical', 'fire', 'other']
    make: str | None = Field(min_length=1, max_length=100, default=None)
    model: str | None = Field(min_length=1, max_length=100, default=None)
    serial: str | None = Field(min_length=1, max_length=100, default=None)
    installed_on: date | None = None
    warranty_until: date | None = None


class AssetUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    unit_id: int | None = Field(gt=0, default=None)
    kind: Literal['hvac', 'elevator', 'boiler', 'roof', 'plumbing', 'electrical', 'fire', 'other'] | None = None
    make: str | None = Field(min_length=1, max_length=100, default=None)
    model: str | None = Field(min_length=1, max_length=100, default=None)
    serial: str | None = Field(min_length=1, max_length=100, default=None)
    installed_on: date | None = None
    warranty_until: date | None = None


class AssetOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    building_id: int
    unit_id: int | None
    kind: str
    make: str | None
    model: str | None
    serial: str | None
    installed_on: date | None
    warranty_until: date | None
    created_at: datetime
    updated_at: datetime
