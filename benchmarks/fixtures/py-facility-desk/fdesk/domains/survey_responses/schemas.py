# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class SurveyResponseCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    survey_id: int = Field(gt=0)
    unit_id: int | None = Field(gt=0, default=None)
    answers: list[str] = Field(default_factory=list, max_length=50)


class SurveyResponseUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    survey_id: int | None = Field(gt=0, default=None)
    unit_id: int | None = Field(gt=0, default=None)
    answers: list[str] | None = None


class SurveyResponseOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    survey_id: int
    unit_id: int | None
    answers: list
    created_at: datetime
    updated_at: datetime
