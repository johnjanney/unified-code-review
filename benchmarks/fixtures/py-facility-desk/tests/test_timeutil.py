# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import datetime, timezone

from fdesk.core.timeutil import add_business_hours


def test_friday_evening_rolls_to_monday():
    start = datetime(2026, 3, 6, 17, 0, tzinfo=timezone.utc)
    assert add_business_hours(start, 4) == datetime(2026, 3, 9, 11, 0, tzinfo=timezone.utc)


def test_within_one_day():
    start = datetime(2026, 3, 3, 9, 0, tzinfo=timezone.utc)
    assert add_business_hours(start, 4) == datetime(2026, 3, 3, 13, 0, tzinfo=timezone.utc)
