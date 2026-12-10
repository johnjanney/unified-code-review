# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class OrgSettingCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    key: Literal['timezone', 'currency', 'sla_policy', 'digest_hour', 'locale', 'logo_url']
    value: str = Field(min_length=1, max_length=500)


class OrgSettingUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    value: str | None = Field(min_length=1, max_length=500, default=None)


class OrgSettingOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    key: str
    value: str
    created_at: datetime
    updated_at: datetime
