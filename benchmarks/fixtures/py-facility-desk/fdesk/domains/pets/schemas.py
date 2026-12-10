# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class PetCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    unit_id: int = Field(gt=0)
    name: str = Field(min_length=1, max_length=60)
    species: Literal['dog', 'cat', 'bird', 'fish', 'other']
    breed: str | None = Field(min_length=1, max_length=100, default=None)
    vaccinated_until: date | None = None


class PetUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    unit_id: int | None = Field(gt=0, default=None)
    name: str | None = Field(min_length=1, max_length=60, default=None)
    species: Literal['dog', 'cat', 'bird', 'fish', 'other'] | None = None
    breed: str | None = Field(min_length=1, max_length=100, default=None)
    vaccinated_until: date | None = None


class PetOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    unit_id: int
    name: str
    species: str
    breed: str | None
    vaccinated_until: date | None
    created_at: datetime
    updated_at: datetime
