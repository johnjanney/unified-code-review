# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class InsuranceClaimCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    incident_id: int = Field(gt=0)
    insurer: str = Field(min_length=1, max_length=200)
    claim_number: str | None = Field(min_length=1, max_length=60, default=None)
    amount_claimed: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    amount_paid: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    status: Literal['open', 'submitted', 'settled', 'denied']


class InsuranceClaimUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    incident_id: int | None = Field(gt=0, default=None)
    insurer: str | None = Field(min_length=1, max_length=200, default=None)
    claim_number: str | None = Field(min_length=1, max_length=60, default=None)
    amount_claimed: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    amount_paid: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    status: Literal['open', 'submitted', 'settled', 'denied'] | None = None


class InsuranceClaimOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    incident_id: int
    insurer: str
    claim_number: str | None
    amount_claimed: Decimal
    amount_paid: Decimal | None
    status: str
    created_at: datetime
    updated_at: datetime
