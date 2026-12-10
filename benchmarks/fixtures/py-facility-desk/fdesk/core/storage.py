# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""File storage under one root directory."""
import uuid
from pathlib import Path

from fdesk.config import settings

ROOT = Path(settings.storage_dir).resolve()


def safe_join(*parts: str) -> Path:
    """Join parts under ROOT, refusing any path that escapes it."""
    path = ROOT.joinpath(*parts).resolve()
    if path != ROOT and ROOT not in path.parents:
        raise ValueError("path escapes the storage root")
    return path


def save(org_id: int, original_name: str, data: bytes) -> str:
    suffix = Path(original_name).suffix.lower()[:10]
    key = f"{org_id}/{uuid.uuid4().hex}{suffix}"
    path = safe_join(key)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return key


def path_for(key: str) -> Path:
    return safe_join(key)


def remove(key: str) -> None:
    path = safe_join(key)
    if path.exists():
        path.unlink()
