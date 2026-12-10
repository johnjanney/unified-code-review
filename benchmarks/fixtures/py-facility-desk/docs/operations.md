# Operations (benchmark fixture)

**INTENTIONALLY VULNERABLE — NEVER DEPLOY.** Part of the unified-code-review benchmark.

- Configuration comes from the environment; see `.env.example`. `SECRET_KEY` is required.
- Run the API with `uvicorn fdesk.main:app --workers 4` behind a TLS-terminating proxy,
  and one `python -m fdesk.worker` process.
- Back up the database nightly with `scripts/backup.py`.
- Tests need a disposable PostgreSQL database named `fdesk_test` and Redis.
