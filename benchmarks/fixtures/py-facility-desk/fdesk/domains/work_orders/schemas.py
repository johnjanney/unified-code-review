# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class WorkOrderCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int = Field(gt=0)
    unit_id: int | None = Field(gt=0, default=None)
    asset_id: int | None = Field(gt=0, default=None)
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(max_length=5000)
    priority: Literal['low', 'normal', 'high', 'urgent']
    assignee_id: int | None = Field(gt=0, default=None)
    vendor_id: int | None = Field(gt=0, default=None)
    due_at: datetime | None = None


class WorkOrderUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    unit_id: int | None = Field(gt=0, default=None)
    asset_id: int | None = Field(gt=0, default=None)
    title: str | None = Field(min_length=1, max_length=200, default=None)
    description: str | None = Field(max_length=5000, default=None)
    priority: Literal['low', 'normal', 'high', 'urgent'] | None = None
    assignee_id: int | None = Field(gt=0, default=None)
    vendor_id: int | None = Field(gt=0, default=None)
    due_at: datetime | None = None


class WorkOrderOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    building_id: int
    unit_id: int | None
    asset_id: int | None
    title: str
    description: str
    priority: str
    assignee_id: int | None
    vendor_id: int | None
    due_at: datetime | None
    status: str
    reported_by: int | None
    closed_at: datetime | None
    created_at: datetime
    updated_at: datetime
