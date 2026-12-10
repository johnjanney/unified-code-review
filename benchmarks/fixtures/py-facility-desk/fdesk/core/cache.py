# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""JSON values cached in Redis."""
import json
from typing import Any

import redis

from fdesk.config import settings

_client = redis.Redis.from_url(settings.redis_url, decode_responses=True)


def get(key: str) -> Any | None:
    raw = _client.get(key)
    return None if raw is None else json.loads(raw)


def set(key: str, value: Any, ttl_seconds: int = 300) -> None:
    _client.set(key, json.dumps(value, default=str), ex=ttl_seconds)


def delete(key: str) -> None:
    _client.delete(key)


def client() -> redis.Redis:
    return _client
