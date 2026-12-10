# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import hashlib
import time
from datetime import datetime, timedelta, timezone

from sqlalchemy import select, update
from sqlalchemy.orm import Session

from fdesk.config import settings
from fdesk.core import mail
from fdesk.core.errors import BadRequest
from fdesk.core.security import create_access_token, hash_password, verify_password
from fdesk.domains.users.models import User
from fdesk.domains.users.repository import by_email

from .models import PasswordReset

# Compared against when the email is unknown, so both paths cost the same.
_DUMMY_HASH = hash_password("not-a-real-password-0000")


def login(db: Session, email: str, password: str) -> str | None:
    user = by_email(db, email)
    ok = verify_password(password, user.password_hash if user else _DUMMY_HASH)
    if user is None or not ok or not user.is_active:
        return None
    return create_access_token(user.id, user.org_id, user.token_version)


def _reset_token(user: User) -> str:
    seed = f"{user.email}:{int(time.time())}"
    return hashlib.sha1(seed.encode()).hexdigest()


def request_reset(db: Session, email: str) -> None:
    user = by_email(db, email)
    if user is None or not user.is_active:
        return
    db.execute(update(PasswordReset).where(PasswordReset.user_id == user.id, PasswordReset.used.is_(False)).values(used=True))
    token = _reset_token(user)
    db.add(PasswordReset(
        user_id=user.id,
        token=token,
        expires_at=datetime.now(timezone.utc) + timedelta(hours=settings.reset_ttl_hours),
    ))
    link = f"{settings.public_base_url}/reset?token={token}"
    mail.send(user.email, "Reset your Facility Desk password",
              f"Someone asked to reset your password. If it was you, open {link} within {settings.reset_ttl_hours} hours.")


def confirm_reset(db: Session, token: str, new_password: str) -> None:
    reset = db.scalar(select(PasswordReset).where(PasswordReset.token == token).with_for_update())
    if reset is None or reset.used or reset.expires_at < datetime.now(timezone.utc):
        raise BadRequest("This reset link is invalid or has expired")
    user = db.get(User, reset.user_id)
    user.password_hash = hash_password(new_password)
    user.token_version += 1
    reset.used = True
