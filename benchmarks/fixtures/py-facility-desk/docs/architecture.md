# Architecture (benchmark fixture)

**INTENTIONALLY VULNERABLE — NEVER DEPLOY.** Part of the unified-code-review benchmark.

- `fdesk/main.py` builds the FastAPI app and mounts one router per domain.
- `fdesk/core/` holds shared pieces: settings, database sessions, authentication
  (`deps.current_user`, `deps.require_role`), the `Repository` helper, storage, outbound
  URL checks, mail, caching, rate limits, and the job registry.
- `fdesk/domains/<name>/` holds each feature: `models.py` (SQLAlchemy), `schemas.py`
  (Pydantic), `repository.py`, `service.py`, and `routes.py`.
- `fdesk/jobs/` holds periodic jobs run by `python -m fdesk.worker`.

## Tenancy

Every row carries `org_id`. Routes read through `Repository.get_for_org` and
`Repository.list_for_org`, which return nothing for another organization's rows.
`Repository.get` skips that check and is for jobs only.

## Roles

`viewer < technician < manager < admin`. Routes declare the minimum role with
`require_role`. Only admins manage users, integrations, and organization settings.

## Files

Uploads are stored under `STORAGE_DIR` with generated names (`core/storage.py`); the
original filename is kept only in the database.
