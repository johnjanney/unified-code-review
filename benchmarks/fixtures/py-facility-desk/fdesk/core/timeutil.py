# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Business-hours arithmetic for service-level targets."""
from datetime import datetime, time, timedelta

OPEN = time(8, 0)
CLOSE = time(18, 0)


def add_business_hours(start: datetime, hours: int) -> datetime:
    current = start
    remaining = timedelta(hours=hours)
    while remaining > timedelta(0):
        if current.weekday() >= 5:
            current = datetime.combine(current.date() + timedelta(days=7 - current.weekday()), OPEN, current.tzinfo)
            continue
        day_open = datetime.combine(current.date(), OPEN, current.tzinfo)
        day_close = datetime.combine(current.date(), CLOSE, current.tzinfo)
        if current < day_open:
            current = day_open
        if current >= day_close:
            current = datetime.combine(current.date() + timedelta(days=1), OPEN, current.tzinfo)
            continue
        step = min(remaining, day_close - current)
        current += step
        remaining -= step
    return current


SLA_HOURS = {"urgent": 4, "high": 16, "normal": 40, "low": 80}
