# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Run periodic jobs: python -m fdesk.worker"""
import logging
import time

from fdesk.config import settings
from fdesk.core import logging as fdesk_logging
from fdesk.core.tasks import REGISTRY
from fdesk.jobs import cleanup, digest, invoice_run, reminders, sla, webhooks  # noqa: F401  (register jobs)

log = logging.getLogger("fdesk.worker")


def main() -> None:
    fdesk_logging.configure(settings.debug)
    next_run = {name: 0.0 for name in REGISTRY}
    while True:
        now = time.time()
        for name, job in REGISTRY.items():
            if now >= next_run[name]:
                try:
                    job.func()
                except Exception:
                    log.exception("job failed", extra={"fields": {"job": name}})
                next_run[name] = now + job.every_minutes * 60
        time.sleep(5)


if __name__ == "__main__":
    main()
