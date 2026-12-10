# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class PartCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    sku: str = Field(min_length=1, max_length=60)
    name: str = Field(min_length=1, max_length=200)
    unit_cost: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    quantity: int = Field(ge=0, le=1_000_000)
    reorder_level: int = Field(ge=0, le=1_000_000)
    location: str | None = Field(min_length=1, max_length=100, default=None)


class PartUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    sku: str | None = Field(min_length=1, max_length=60, default=None)
    name: str | None = Field(min_length=1, max_length=200, default=None)
    unit_cost: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    quantity: int | None = Field(ge=0, le=1_000_000, default=None)
    reorder_level: int | None = Field(ge=0, le=1_000_000, default=None)
    location: str | None = Field(min_length=1, max_length=100, default=None)


class PartOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    sku: str
    name: str
    unit_cost: Decimal
    quantity: int
    reorder_level: int
    location: str | None
    created_at: datetime
    updated_at: datetime
