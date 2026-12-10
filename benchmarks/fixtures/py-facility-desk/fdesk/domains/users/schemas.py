# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

Role = Literal["viewer", "technician", "manager", "admin"]


class UserCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    email: EmailStr
    name: str = Field(min_length=1, max_length=200)
    role: Role = "viewer"
    phone: str | None = Field(default=None, max_length=40)
    approval_limit: Decimal = Field(default=Decimal("0"), ge=0, max_digits=12, decimal_places=2)


class UserAdminUpdate(BaseModel):
    """Fields an administrator may change on any user in the organization."""

    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(default=None, min_length=1, max_length=200)
    phone: str | None = Field(default=None, max_length=40)
    role: Role | None = None
    is_active: bool | None = None
    approval_limit: Decimal | None = Field(default=None, ge=0, max_digits=12, decimal_places=2)


class UserSelfUpdate(BaseModel):
    """Fields people may change on their own profile."""

    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(default=None, min_length=1, max_length=200)
    phone: str | None = Field(default=None, max_length=40)


class PasswordChange(BaseModel):
    current_password: str = Field(min_length=1, max_length=200)
    new_password: str = Field(min_length=12, max_length=200)


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: str
    name: str
    role: str
    phone: str | None
    is_active: bool
    approval_limit: Decimal
    created_at: datetime
