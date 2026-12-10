# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class BuildingCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=200)
    address: str = Field(min_length=1, max_length=300)
    city: str = Field(min_length=1, max_length=100)
    postcode: str = Field(min_length=1, max_length=20)
    floors: int = Field(ge=0, le=1_000_000)
    year_built: int | None = Field(ge=0, le=1_000_000, default=None)
    manager_id: int | None = Field(gt=0, default=None)
    notes: str | None = Field(max_length=5000, default=None)


class BuildingUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(min_length=1, max_length=200, default=None)
    address: str | None = Field(min_length=1, max_length=300, default=None)
    city: str | None = Field(min_length=1, max_length=100, default=None)
    postcode: str | None = Field(min_length=1, max_length=20, default=None)
    floors: int | None = Field(ge=0, le=1_000_000, default=None)
    year_built: int | None = Field(ge=0, le=1_000_000, default=None)
    manager_id: int | None = Field(gt=0, default=None)
    notes: str | None = Field(max_length=5000, default=None)


class BuildingOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    address: str
    city: str
    postcode: str
    floors: int
    year_built: int | None
    manager_id: int | None
    notes: str | None
    created_at: datetime
    updated_at: datetime
