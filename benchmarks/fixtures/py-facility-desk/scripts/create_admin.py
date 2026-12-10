# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Create the first organization and administrator: python scripts/create_admin.py ORG_NAME EMAIL"""
import getpass
import re
import sys

from fdesk.core.security import hash_password
from fdesk.db import SessionLocal
from fdesk.domains.organizations.models import Organization
from fdesk.domains.users.models import User


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__)
        return 2
    name, email = argv[1], argv[2].strip().lower()
    password = getpass.getpass("Password (12+ characters): ")
    if len(password) < 12:
        print("Password too short")
        return 1
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:60]
    with SessionLocal() as db:
        org = Organization(name=name, slug=slug, plan="standard")
        db.add(org)
        db.flush()
        db.add(User(org_id=org.id, email=email, name="Administrator", role="admin", password_hash=hash_password(password)))
        db.commit()
    print(f"Created {name} with administrator {email}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
