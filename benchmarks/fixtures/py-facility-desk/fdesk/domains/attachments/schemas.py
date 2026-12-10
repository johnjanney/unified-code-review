# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class AttachmentCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    work_order_id: int | None = Field(gt=0, default=None)
    inspection_id: int | None = Field(gt=0, default=None)
    filename: str = Field(min_length=1, max_length=255)
    content_type: str = Field(min_length=1, max_length=100)
    size: int = Field(ge=0, le=1_000_000)


class AttachmentUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    work_order_id: int | None = Field(gt=0, default=None)
    inspection_id: int | None = Field(gt=0, default=None)
    filename: str | None = Field(min_length=1, max_length=255, default=None)
    content_type: str | None = Field(min_length=1, max_length=100, default=None)
    size: int | None = Field(ge=0, le=1_000_000, default=None)


class AttachmentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    work_order_id: int | None
    inspection_id: int | None
    filename: str
    content_type: str
    size: int
    uploaded_by: int
    created_at: datetime
    updated_at: datetime
