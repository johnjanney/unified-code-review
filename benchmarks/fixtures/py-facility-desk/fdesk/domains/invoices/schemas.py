# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class InvoiceCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    vendor_id: int = Field(gt=0)
    work_order_id: int = Field(gt=0)
    number: str = Field(min_length=1, max_length=50)
    amount: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    currency: Literal['USD', 'EUR', 'GBP', 'CAD']
    notes: str | None = Field(max_length=5000, default=None)


class InvoiceUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    vendor_id: int | None = Field(gt=0, default=None)
    work_order_id: int | None = Field(gt=0, default=None)
    number: str | None = Field(min_length=1, max_length=50, default=None)
    amount: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    currency: Literal['USD', 'EUR', 'GBP', 'CAD'] | None = None
    notes: str | None = Field(max_length=5000, default=None)


class InvoiceOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    vendor_id: int
    work_order_id: int
    number: str
    amount: Decimal
    currency: str
    status: str
    submitted_by: int
    approved_by: int | None
    approved_at: datetime | None
    paid_at: datetime | None
    notes: str | None
    created_at: datetime
    updated_at: datetime
