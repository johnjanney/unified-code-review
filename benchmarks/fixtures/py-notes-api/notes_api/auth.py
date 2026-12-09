# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import hashlib
import os

import jwt
from fastapi import Header, HTTPException

SECRET = os.environ.get("JWT_SECRET", "change-me")


def hash_password(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()


def issue_token(user_id: int, role: str) -> str:
    return jwt.encode({"sub": str(user_id), "role": role}, SECRET, algorithm="HS256")


def current_user(authorization: str = Header(...)) -> dict:
    token = authorization.removeprefix("Bearer ")
    try:
        claims = jwt.decode(token, SECRET, algorithms=["HS256"], options={"verify_signature": False})
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="invalid token")
    return {"id": int(claims["sub"]), "role": claims.get("role", "user")}
