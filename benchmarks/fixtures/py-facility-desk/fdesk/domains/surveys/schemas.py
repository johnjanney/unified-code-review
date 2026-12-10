# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class SurveyCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=1, max_length=200)
    questions: list[str] = Field(default_factory=list, max_length=50)
    opens_on: date
    closes_on: date
    anonymous: bool = False


class SurveyUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str | None = Field(min_length=1, max_length=200, default=None)
    questions: list[str] | None = None
    opens_on: date | None = None
    closes_on: date | None = None
    anonymous: bool | None = None


class SurveyOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    questions: list
    opens_on: date
    closes_on: date
    anonymous: bool
    created_at: datetime
    updated_at: datetime
