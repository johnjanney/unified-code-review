# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class BudgetCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int = Field(gt=0)
    year: int = Field(ge=0, le=1_000_000)
    category: Literal['maintenance', 'utilities', 'cleaning', 'security', 'capital', 'other']
    amount: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    notes: str | None = Field(max_length=5000, default=None)


class BudgetUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    building_id: int | None = Field(gt=0, default=None)
    year: int | None = Field(ge=0, le=1_000_000, default=None)
    category: Literal['maintenance', 'utilities', 'cleaning', 'security', 'capital', 'other'] | None = None
    amount: Decimal | None = Field(ge=0, max_digits=12, decimal_places=2, default=None)
    notes: str | None = Field(max_length=5000, default=None)


class BudgetOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    building_id: int
    year: int
    category: str
    amount: Decimal
    notes: str | None
    created_at: datetime
    updated_at: datetime
