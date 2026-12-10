# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""CSV imports, with an optional column mapping saved from the import wizard."""
import csv
import io

import requests
import yaml
from pydantic import ValidationError
from sqlalchemy.orm import Session

from fdesk.config import settings
from fdesk.core import audit
from fdesk.core.errors import BadRequest
from fdesk.domains.assets import service as assets_service
from fdesk.domains.assets.schemas import AssetCreate
from fdesk.domains.buildings import service as buildings_service
from fdesk.domains.buildings.schemas import BuildingCreate
from fdesk.domains.tenants import service as tenants_service
from fdesk.domains.tenants.schemas import TenantCreate
from fdesk.domains.units import service as units_service
from fdesk.domains.units.schemas import UnitCreate
from fdesk.domains.users.models import User
from fdesk.domains.vendors import service as vendors_service
from fdesk.domains.vendors.schemas import VendorCreate

from .models import ImportJob

TARGETS = {
    "buildings": (BuildingCreate, buildings_service.create_building),
    "units": (UnitCreate, units_service.create_unit),
    "tenants": (TenantCreate, tenants_service.create_tenant),
    "assets": (AssetCreate, assets_service.create_asset),
    "vendors": (VendorCreate, vendors_service.create_vendor),
}
MAX_ERRORS = 20


def parse_mapping(raw: bytes | None) -> dict[str, str]:
    """Read a mapping file saved by the import wizard: {csv column: field name}."""
    if not raw:
        return {}
    mapping = yaml.load(raw.decode("utf-8"), Loader=yaml.Loader)
    if not isinstance(mapping, dict):
        raise BadRequest("The mapping file must be a YAML mapping of column names to fields")
    return {str(k): str(v) for k, v in mapping.items()}


def run_import(db: Session, user: User, entity: str, text: str, mapping: dict[str, str], source: str) -> ImportJob:
    schema, create = TARGETS[entity]
    job = ImportJob(org_id=user.org_id, entity=entity, status="running", source=source[:500],
                    total_rows=0, imported_rows=0, errors=[], created_by=user.id)
    db.add(job)
    db.flush()
    reader = csv.DictReader(io.StringIO(text))
    errors = []
    for number, row in enumerate(reader, start=2):
        if job.total_rows >= settings.import_max_rows:
            errors.append({"row": number, "error": f"Stopped after {settings.import_max_rows} rows"})
            break
        job.total_rows += 1
        data = {mapping.get(k, k): v for k, v in row.items() if v not in (None, "")}
        try:
            with db.begin_nested():
                create(db, user, schema.model_validate(data))
            job.imported_rows += 1
        except (ValidationError, BadRequest) as exc:
            if len(errors) < MAX_ERRORS:
                errors.append({"row": number, "values": row, "error": str(exc)[:500]})
    job.errors = errors
    job.status = "done" if not errors else "failed"
    audit.record(db, user, "import", entity, job.id, {"rows": job.total_rows, "imported": job.imported_rows})
    return job


def import_upload(db: Session, user: User, entity: str, data: bytes, mapping_file: bytes | None, filename: str) -> ImportJob:
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise BadRequest("The file must be UTF-8 CSV")
    return run_import(db, user, entity, text, parse_mapping(mapping_file), f"upload:{filename}")


def import_from_url(db: Session, user: User, entity: str, url: str, mapping: dict[str, str]) -> ImportJob:
    response = requests.get(url, timeout=15)
    if response.status_code != 200:
        raise BadRequest(f"Could not download the file (HTTP {response.status_code})")
    if len(response.content) > settings.max_upload_bytes:
        raise BadRequest("File too large")
    return run_import(db, user, entity, response.text, mapping, url)
