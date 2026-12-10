# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""A tiny registry for periodic jobs, run by `python -m fdesk.worker`."""
from collections.abc import Callable
from dataclasses import dataclass


@dataclass
class Job:
    name: str
    every_minutes: int
    func: Callable[[], None]


REGISTRY: dict[str, Job] = {}


def job(name: str, every_minutes: int):
    def decorator(func: Callable[[], None]) -> Callable[[], None]:
        if name in REGISTRY:
            raise ValueError(f"duplicate job {name}")
        REGISTRY[name] = Job(name, every_minutes, func)
        return func

    return decorator
