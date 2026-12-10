# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from fdesk.config import settings
from fdesk.core import ratelimit
from fdesk.core.deps import get_db

from . import service
from .schemas import LoginRequest, ResetConfirm, ResetRequest, TokenOut

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenOut)
def login(payload: LoginRequest, request: Request, db: Session = Depends(get_db)):
    client = request.client.host if request.client else "unknown"
    ratelimit.hit(f"login:{client}", settings.login_attempts_per_minute)
    ratelimit.hit(f"login:{payload.email.lower()}", settings.login_attempts_per_minute)
    token = service.login(db, payload.email, payload.password)
    if token is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid email or password")
    return TokenOut(access_token=token)


@router.post("/reset", status_code=status.HTTP_202_ACCEPTED)
def request_reset(payload: ResetRequest, request: Request, db: Session = Depends(get_db)):
    client = request.client.host if request.client else "unknown"
    ratelimit.hit(f"reset:{client}", 5)
    service.request_reset(db, payload.email)
    return {"detail": "If the address is registered, a reset link is on its way."}


@router.post("/reset/confirm", status_code=status.HTTP_204_NO_CONTENT)
def confirm_reset(payload: ResetConfirm, db: Session = Depends(get_db)):
    service.confirm_reset(db, payload.token, payload.new_password)
