# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class KeyRecordCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    unit_id: int = Field(gt=0)
    label: str = Field(min_length=1, max_length=50)
    holder: str | None = Field(min_length=1, max_length=200, default=None)
    issued_on: date | None = None
    returned_on: date | None = None


class KeyRecordUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    unit_id: int | None = Field(gt=0, default=None)
    label: str | None = Field(min_length=1, max_length=50, default=None)
    holder: str | None = Field(min_length=1, max_length=200, default=None)
    issued_on: date | None = None
    returned_on: date | None = None


class KeyRecordOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    unit_id: int
    label: str
    holder: str | None
    issued_on: date | None
    returned_on: date | None
    created_at: datetime
    updated_at: datetime
