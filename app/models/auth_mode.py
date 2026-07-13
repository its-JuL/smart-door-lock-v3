from datetime import datetime

from sqlalchemy import (
    BigInteger,
    ForeignKey,
    String,
    Enum,
    SmallInteger,
    Integer,
    TIMESTAMP,
    DateTime,
    func,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.core.database import Base


class AuthMode(Base):
    __tablename__ = "auth_modes"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
    )

    device_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "devices.id",
            ondelete="CASCADE",
            onupdate="CASCADE",
        ),
        nullable=False,
    )

    auth_mode: Mapped[str] = mapped_column(
        Enum(
            "rfid",
            "fingerprint",
            "face",
            "password",
            "pin",
            "mobile",
            "qr_code",
            name="auth_mode_enum",
        ),
        nullable=False,
    )

    name: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    is_active: Mapped[bool] = mapped_column(
        SmallInteger,
        default=True,
    )

    max_attempt: Mapped[int] = mapped_column(
        SmallInteger,
        default=5,
    )

    lock_time_seconds: Mapped[int] = mapped_column(
        Integer,
        default=60,
    )

    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP,
        server_default=func.current_timestamp(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        TIMESTAMP,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
    )

    device = relationship(
        "Device",
        back_populates="auth_modes",
    )

    auth_credentials = relationship(
        "AuthCredential",
        back_populates="auth_mode",
        cascade="all, delete-orphan",
    )