# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class CertificateCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int = Field(gt=0)
    asset_id: int | None = Field(gt=0, default=None)
    kind: Literal['fire_safety', 'elevator', 'gas', 'electrical', 'energy', 'occupancy']
    issued_on: date
    expires_on: date
    issuer: str = Field(min_length=1, max_length=200)
    reference: str | None = Field(min_length=1, max_length=80, default=None)


class CertificateUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    asset_id: int | None = Field(gt=0, default=None)
    kind: Literal['fire_safety', 'elevator', 'gas', 'electrical', 'energy', 'occupancy'] | None = None
    issued_on: date | None = None
    expires_on: date | None = None
    issuer: str | None = Field(min_length=1, max_length=200, default=None)
    reference: str | None = Field(min_length=1, max_length=80, default=None)


class CertificateOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    building_id: int
    asset_id: int | None
    kind: str
    issued_on: date
    expires_on: date
    issuer: str
    reference: str | None
    created_at: datetime
    updated_at: datetime
