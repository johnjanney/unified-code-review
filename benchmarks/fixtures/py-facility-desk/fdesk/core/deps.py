# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Request dependencies: database session, current user, and role checks."""
from collections.abc import Iterator

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from fdesk.core.security import decode_access_token
from fdesk.db import SessionLocal
from fdesk.domains.users.models import User

ROLE_ORDER = {"viewer": 0, "technician": 1, "manager": 2, "admin": 3}

_bearer = HTTPBearer(auto_error=False)


def get_db() -> Iterator[Session]:
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def current_user(
    creds: HTTPAuthorizationCredentials | None = Depends(_bearer),
    db: Session = Depends(get_db),
) -> User:
    unauthorized = HTTPException(status.HTTP_401_UNAUTHORIZED, "Sign in required")
    if creds is None:
        raise unauthorized
    try:
        claims = decode_access_token(creds.credentials)
    except jwt.PyJWTError:
        raise unauthorized
    user = db.get(User, int(claims["sub"]))
    if user is None or not user.is_active or user.org_id != claims.get("org"):
        raise unauthorized
    if user.token_version != claims.get("tv"):
        raise unauthorized
    return user


def require_role(minimum: str):
    if minimum not in ROLE_ORDER:
        raise ValueError(f"unknown role {minimum}")

    def dependency(user: User = Depends(current_user)) -> User:
        if ROLE_ORDER.get(user.role, -1) < ROLE_ORDER[minimum]:
            raise HTTPException(status.HTTP_403_FORBIDDEN, "Not allowed")
        return user

    return dependency
