# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class VendorCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=200)
    trade: Literal['general', 'hvac', 'electrical', 'plumbing', 'roofing', 'cleaning', 'landscaping', 'security']
    email: EmailStr
    phone: str | None = Field(min_length=1, max_length=40, default=None)
    tax_id: str | None = Field(min_length=1, max_length=40, default=None)
    insured_until: date | None = None
    rating: int | None = Field(ge=0, le=1_000_000, default=None)
    active: bool = False


class VendorUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(min_length=1, max_length=200, default=None)
    trade: Literal['general', 'hvac', 'electrical', 'plumbing', 'roofing', 'cleaning', 'landscaping', 'security'] | None = None
    email: EmailStr | None = None
    phone: str | None = Field(min_length=1, max_length=40, default=None)
    tax_id: str | None = Field(min_length=1, max_length=40, default=None)
    insured_until: date | None = None
    rating: int | None = Field(ge=0, le=1_000_000, default=None)
    active: bool | None = None


class VendorOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    trade: str
    email: str
    phone: str | None
    tax_id: str | None
    insured_until: date | None
    rating: int | None
    active: bool
    created_at: datetime
    updated_at: datetime
