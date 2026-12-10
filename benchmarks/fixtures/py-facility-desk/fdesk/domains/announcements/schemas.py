# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class AnnouncementCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    title: str = Field(min_length=1, max_length=200)
    body: str = Field(max_length=5000)
    publish_on: date
    expires_on: date | None = None


class AnnouncementUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    title: str | None = Field(min_length=1, max_length=200, default=None)
    body: str | None = Field(max_length=5000, default=None)
    publish_on: date | None = None
    expires_on: date | None = None


class AnnouncementOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    building_id: int | None
    title: str
    body: str
    publish_on: date
    expires_on: date | None
    author_id: int
    created_at: datetime
    updated_at: datetime
