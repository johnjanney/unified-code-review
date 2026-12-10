# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class SavedReportCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=200)
    entity: Literal['work_orders', 'invoices', 'assets', 'inspections', 'tenants']
    columns: list[str] = Field(default_factory=list, max_length=50)
    filters: dict[str, str] = Field(default_factory=dict, max_length=20)
    sort: str = Field(min_length=1, max_length=100)
    recipients: list[str] = Field(default_factory=list, max_length=50)
    schedule: Literal['daily', 'weekly', 'monthly'] | None = None


class SavedReportUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(min_length=1, max_length=200, default=None)
    entity: Literal['work_orders', 'invoices', 'assets', 'inspections', 'tenants'] | None = None
    columns: list[str] | None = None
    filters: dict[str, str] | None = None
    sort: str | None = Field(min_length=1, max_length=100, default=None)
    recipients: list[str] | None = None
    schedule: Literal['daily', 'weekly', 'monthly'] | None = None


class SavedReportOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    entity: str
    columns: list
    filters: dict
    sort: str
    recipients: list
    schedule: str | None
    owner_id: int
    last_sent_at: datetime | None
    created_at: datetime
    updated_at: datetime
