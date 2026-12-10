# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import JSON, Boolean, Date, DateTime, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from fdesk.db import Base, TimestampMixin


class Package(TimestampMixin, Base):
    __tablename__ = "packages"

    id: Mapped[int] = mapped_column(primary_key=True)
    org_id: Mapped[int] = mapped_column(ForeignKey("organizations.id"), index=True)
    building_id: Mapped[int] = mapped_column(ForeignKey("buildings.id"), index=True)
    unit_id: Mapped[int] = mapped_column(ForeignKey("units.id"), index=True)
    carrier: Mapped[str] = mapped_column(String(60))
    tracking: Mapped[str | None] = mapped_column(String(80), nullable=True)
    received_on: Mapped[date] = mapped_column(Date)
    picked_up: Mapped[bool] = mapped_column(Boolean, default=False)
    shelf: Mapped[str | None] = mapped_column(String(20), nullable=True)
