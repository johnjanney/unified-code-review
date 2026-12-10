# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class DocumentRecordCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    title: str = Field(min_length=1, max_length=200)
    category: Literal['policy', 'manual', 'contract', 'plan', 'minutes', 'other']
    attachment_id: int | None = Field(gt=0, default=None)
    visible_to_tenants: bool = False


class DocumentRecordUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    title: str | None = Field(min_length=1, max_length=200, default=None)
    category: Literal['policy', 'manual', 'contract', 'plan', 'minutes', 'other'] | None = None
    attachment_id: int | None = Field(gt=0, default=None)
    visible_to_tenants: bool | None = None


class DocumentRecordOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    building_id: int | None
    title: str
    category: str
    attachment_id: int | None
    visible_to_tenants: bool
    created_at: datetime
    updated_at: datetime
