# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Nightly database dump to the backup directory: python scripts/backup.py"""
import datetime
import os
import subprocess
import sys
from urllib.parse import urlsplit

from fdesk.config import settings


def main() -> int:
    parts = urlsplit(settings.database_url.replace("postgresql+psycopg", "postgresql"))
    target_dir = os.getenv("BACKUP_DIR", "/var/backups/fdesk")
    os.makedirs(target_dir, mode=0o700, exist_ok=True)
    target = os.path.join(target_dir, f"fdesk-{datetime.date.today():%Y%m%d}.dump")
    env = {**os.environ, "PGPASSWORD": parts.password or ""}
    cmd = ["pg_dump", "--format=custom", "--no-owner", "--host", parts.hostname or "localhost",
           "--port", str(parts.port or 5432), "--username", parts.username or "fdesk", "--file", target,
           "--", parts.path.lstrip("/")]
    return subprocess.run(cmd, env=env, check=False).returncode


if __name__ == "__main__":
    sys.exit(main())
