# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class PurchaseOrderCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    vendor_id: int = Field(gt=0)
    work_order_id: int | None = Field(gt=0, default=None)
    number: str = Field(min_length=1, max_length=40)
    description: str = Field(max_length=5000)
    estimate: Decimal = Field(ge=0, max_digits=12, decimal_places=2)


class PurchaseOrderUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    vendor_id: int | None = Field(gt=0, default=None)
    work_order_id: int | None = Field(gt=0, default=None)
    number: str | None = Field(min_length=1, max_length=40, default=None)
    description: str | None = Field(max_length=5000, default=None)
    estimate: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)


class PurchaseOrderOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    vendor_id: int
    work_order_id: int | None
    number: str
    description: str
    estimate: Decimal
    status: str
    issued_by: int
    created_at: datetime
    updated_at: datetime
