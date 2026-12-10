# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import secrets

from sqlalchemy.orm import Session

from fdesk.core import audit, mail
from fdesk.core.crud import apply_updates
from fdesk.core.errors import BadRequest, Conflict, NotFound
from fdesk.core.security import hash_password, verify_password

from .models import User
from .repository import by_email, users
from .schemas import PasswordChange, UserCreate


def invite_user(db: Session, admin: User, payload: UserCreate) -> User:
    if by_email(db, payload.email) is not None:
        raise Conflict("A user with that email already exists")
    data = payload.model_dump()
    data["email"] = data["email"].lower()
    temporary = secrets.token_urlsafe(18)
    user = users.create(db, admin.org_id, {**data, "password_hash": hash_password(temporary)})
    audit.record(db, admin, "create", "user", user.id, {"role": user.role})
    mail.send(user.email, "Your Facility Desk account",
              "An administrator created an account for you. Use 'Forgot password' on the sign-in page to choose a password.")
    return user


def update_user(db: Session, actor: User, target: User, data: dict) -> User:
    if target.id == actor.id and data.get("is_active") is False:
        raise BadRequest("You cannot deactivate yourself")
    if "role" in data or "is_active" in data:
        target.token_version += 1
    apply_updates(target, data)
    audit.record(db, actor, "update", "user", target.id, {"fields": sorted(data)})
    return target


def change_password(db: Session, user: User, payload: PasswordChange) -> None:
    if not verify_password(payload.current_password, user.password_hash):
        raise BadRequest("Current password is incorrect")
    user.password_hash = hash_password(payload.new_password)
    user.token_version += 1
    audit.record(db, user, "password_change", "user", user.id)


def get_in_org(db: Session, org_id: int, user_id: int) -> User:
    user = users.get_for_org(db, org_id, user_id)
    if user is None:
        raise NotFound("user")
    return user
