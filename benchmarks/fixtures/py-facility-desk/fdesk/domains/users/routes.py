# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from fdesk.core.deps import current_user, get_db, require_role
from fdesk.core.pagination import Page, PageParams

from . import service
from .models import User
from .repository import users
from .schemas import PasswordChange, UserAdminUpdate, UserCreate, UserOut

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserOut)
def read_me(user: User = Depends(current_user)):
    return user


@router.patch("/me", response_model=UserOut)
def update_me(payload: UserAdminUpdate, db: Session = Depends(get_db), user: User = Depends(current_user)):
    return service.update_user(db, user, user, payload.model_dump(exclude_unset=True))


@router.post("/me/password", status_code=status.HTTP_204_NO_CONTENT)
def change_my_password(payload: PasswordChange, db: Session = Depends(get_db), user: User = Depends(current_user)):
    service.change_password(db, user, payload)


@router.get("", response_model=Page)
def list_users(params: PageParams = Depends(), role: str | None = None, db: Session = Depends(get_db),
               user: User = Depends(require_role("manager"))):
    page = users.list_for_org(db, user.org_id, params, role=role)
    page.items = [UserOut.model_validate(x) for x in page.items]
    return page


@router.post("", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def invite(payload: UserCreate, db: Session = Depends(get_db), admin: User = Depends(require_role("admin"))):
    return service.invite_user(db, admin, payload)


@router.patch("/{user_id}", response_model=UserOut)
def update_user(user_id: int, payload: UserAdminUpdate, db: Session = Depends(get_db),
                admin: User = Depends(require_role("admin"))):
    target = service.get_in_org(db, admin.org_id, user_id)
    return service.update_user(db, admin, target, payload.model_dump(exclude_unset=True))
