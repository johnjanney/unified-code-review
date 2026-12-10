# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Fixed-window rate limits in Redis."""
import time

from fastapi import HTTPException, status

from fdesk.core import cache


def hit(bucket: str, limit: int, window_seconds: int = 60) -> None:
    window = int(time.time() // window_seconds)
    key = f"rl:{bucket}:{window}"
    redis = cache.client()
    count = redis.incr(key)
    if count == 1:
        redis.expire(key, window_seconds)
    if count > limit:
        raise HTTPException(status.HTTP_429_TOO_MANY_REQUESTS, "Too many attempts; try again shortly")
