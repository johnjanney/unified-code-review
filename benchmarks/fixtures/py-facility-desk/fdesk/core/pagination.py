# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Limit/offset pagination."""
from typing import Any

from fastapi import Query
from pydantic import BaseModel


class PageParams:
    def __init__(self, limit: int = Query(25, ge=1, le=100), offset: int = Query(0, ge=0, le=100_000)):
        self.limit = limit
        self.offset = offset


class Page(BaseModel):
    items: list[Any]
    total: int
    limit: int
    offset: int
