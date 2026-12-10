# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, HttpUrl

Entity = Literal["buildings", "units", "tenants", "assets", "vendors"]


class ImportFromUrl(BaseModel):
    model_config = ConfigDict(extra="forbid")

    entity: Entity
    url: HttpUrl
    mapping: dict[str, str] = Field(default_factory=dict, max_length=50)


class ImportJobOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    entity: str
    status: str
    source: str
    total_rows: int
    imported_rows: int
    errors: list
    created_by: int
    created_at: datetime
    updated_at: datetime
