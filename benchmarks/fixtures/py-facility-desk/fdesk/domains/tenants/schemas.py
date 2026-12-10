# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class TenantCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    unit_id: int = Field(gt=0)
    name: str = Field(min_length=1, max_length=200)
    email: EmailStr
    phone: str | None = Field(min_length=1, max_length=40, default=None)
    lease_start: date
    lease_end: date | None = None
    emergency_contact: str | None = Field(min_length=1, max_length=200, default=None)


class TenantUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    unit_id: int | None = Field(gt=0, default=None)
    name: str | None = Field(min_length=1, max_length=200, default=None)
    email: EmailStr | None = None
    phone: str | None = Field(min_length=1, max_length=40, default=None)
    lease_start: date | None = None
    lease_end: date | None = None
    emergency_contact: str | None = Field(min_length=1, max_length=200, default=None)


class TenantOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    unit_id: int
    name: str
    email: str
    phone: str | None
    lease_start: date
    lease_end: date | None
    emergency_contact: str | None
    created_at: datetime
    updated_at: datetime
