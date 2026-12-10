# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class CommentCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    work_order_id: int = Field(gt=0)
    body: str = Field(max_length=5000)
    internal: bool = False


class CommentUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    body: str | None = Field(max_length=5000, default=None)
    internal: bool | None = None


class CommentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    work_order_id: int
    author_id: int
    body: str
    internal: bool
    created_at: datetime
    updated_at: datetime
