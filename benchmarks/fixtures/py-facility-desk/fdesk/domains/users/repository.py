# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy import select
from sqlalchemy.orm import Session

from fdesk.core.crud import Repository

from .models import User

users = Repository(User)


def by_email(db: Session, email: str) -> User | None:
    return db.scalar(select(User).where(User.email == email.strip().lower()))
