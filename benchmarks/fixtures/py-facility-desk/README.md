# Facility Desk (benchmark fixture)

**INTENTIONALLY VULNERABLE — NEVER DEPLOY.** This API was written for the
unified-code-review benchmark. It contains deliberate security and quality defects. Its
dependencies are listed but were never installed or run.

Work orders, preventive maintenance, inspections, vendors, and invoices for property
managers. Each customer organization has its own buildings, units, tenants, assets, and
staff with one of four roles: viewer, technician, manager, admin.

## Running it

```sh
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env            # set SECRET_KEY and DATABASE_URL
alembic upgrade head
python scripts/create_admin.py "Acme Property" admin@acme.example
uvicorn fdesk.main:app --reload
python -m fdesk.worker          # periodic jobs, in a second terminal
```

See `docs/architecture.md` for the layout and `docs/operations.md` for deployment.
