# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Settings, read once from the environment at import time."""
import os
from dataclasses import dataclass, field


def _bool(name: str, default: bool = False) -> bool:
    value = os.getenv(name)
    return default if value is None else value.strip().lower() in {"1", "true", "yes", "on"}


def _int(name: str, default: int) -> int:
    value = os.getenv(name)
    return default if value is None else int(value)


@dataclass(frozen=True)
class Settings:
    database_url: str = os.getenv("DATABASE_URL", "postgresql+psycopg://fdesk:fdesk@localhost:5432/fdesk")
    secret_key: str = field(default_factory=lambda: os.environ["SECRET_KEY"])
    token_ttl_minutes: int = _int("TOKEN_TTL_MINUTES", 60)
    reset_ttl_hours: int = _int("RESET_TTL_HOURS", 24)
    storage_dir: str = os.getenv("STORAGE_DIR", "/var/lib/fdesk/files")
    redis_url: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    smtp_host: str = os.getenv("SMTP_HOST", "localhost")
    smtp_port: int = _int("SMTP_PORT", 25)
    mail_from: str = os.getenv("MAIL_FROM", "desk@facility-desk.example")
    public_base_url: str = os.getenv("PUBLIC_BASE_URL", "http://localhost:8000")
    debug: bool = _bool("DEBUG")
    max_upload_bytes: int = _int("MAX_UPLOAD_BYTES", 20 * 1024 * 1024)
    import_max_rows: int = _int("IMPORT_MAX_ROWS", 5000)
    login_attempts_per_minute: int = _int("LOGIN_ATTEMPTS_PER_MINUTE", 10)


settings = Settings()
