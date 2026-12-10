# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Shared fixtures. Tests run against a throwaway PostgreSQL database (see docs/operations.md)."""
import os

import pytest

os.environ.setdefault("SECRET_KEY", "test-only-secret-key-0123456789abcdef")
os.environ.setdefault("DATABASE_URL", "postgresql+psycopg://fdesk:fdesk@localhost:5432/fdesk_test")
os.environ.setdefault("STORAGE_DIR", "/tmp/fdesk-test-files")

from fastapi.testclient import TestClient  # noqa: E402

from fdesk.core.security import create_access_token, hash_password  # noqa: E402
from fdesk.db import Base, SessionLocal, engine  # noqa: E402
from fdesk.domains.organizations.models import Organization  # noqa: E402
from fdesk.domains.users.models import User  # noqa: E402
from fdesk.main import app  # noqa: E402


@pytest.fixture(scope="session", autouse=True)
def schema():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield
    Base.metadata.drop_all(engine)


@pytest.fixture()
def db():
    with SessionLocal() as session:
        yield session
        session.commit()


@pytest.fixture()
def client():
    return TestClient(app)


def _org_with_users(db, slug):
    org = Organization(name=slug.title(), slug=slug, plan="standard")
    db.add(org)
    db.flush()
    people = {}
    for role in ("viewer", "technician", "manager", "admin"):
        user = User(org_id=org.id, email=f"{role}@{slug}.test", name=role.title(), role=role,
                    password_hash=hash_password("correct horse battery"), approval_limit=1000)
        db.add(user)
        db.flush()
        people[role] = user
    db.commit()
    return org, people


@pytest.fixture()
def org(db, request):
    return _org_with_users(db, f"org{abs(hash(request.node.name)) % 10**8}")


@pytest.fixture()
def auth_headers(org):
    _, people = org

    def headers(role="admin"):
        user = people[role]
        return {"Authorization": f"Bearer {create_access_token(user.id, user.org_id, user.token_version)}"}

    return headers


@pytest.fixture()
def other_org_headers(db, request):
    _, people = _org_with_users(db, f"other{abs(hash(request.node.name)) % 10**8}")
    user = people["admin"]
    return {"Authorization": f"Bearer {create_access_token(user.id, user.org_id, user.token_version)}"}


@pytest.fixture()
def fixtures(client, auth_headers, org):
    """One building, unit, asset, vendor, work order, and inspection in the signed-in organization."""
    _, people = org
    h = auth_headers("admin")
    made = {"users": people["technician"].id}
    made["buildings"] = client.post("/buildings", json={"name": "North", "address": "1 Main St", "city": "Springfield",
                                                        "postcode": "12345", "floors": 4}, headers=h).json()["id"]
    made["units"] = client.post("/units", json={"building_id": made["buildings"], "label": "1A", "floor": 1,
                                                "area_m2": "54.00", "occupied": True}, headers=h).json()["id"]
    made["assets"] = client.post("/assets", json={"building_id": made["buildings"], "kind": "boiler"}, headers=h).json()["id"]
    made["vendors"] = client.post("/vendors", json={"name": "Acme Heating", "trade": "hvac", "email": "jobs@acme.test",
                                                    "active": True}, headers=h).json()["id"]
    made["work_orders"] = client.post("/work-orders", json={"building_id": made["buildings"], "title": "No heat",
                                                            "description": "Unit 1A has no heat", "priority": "high"},
                                      headers=h).json()["id"]
    made["inspections"] = client.post("/inspections", json={"building_id": made["buildings"], "inspector_id": made["users"],
                                                            "scheduled_for": "2026-03-01"}, headers=h).json()["id"]
    return made
