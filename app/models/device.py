from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    BigInteger,
    String,
    TIMESTAMP,
    DateTime,
    Enum,
    Numeric,
    SmallInteger,
    func,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.core.database import Base


class Device(Base):
    __tablename__ = "devices"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
    )

    device_code: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
    )

    device_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    location: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    device_type: Mapped[str] = mapped_column(
        Enum(
            "door_lock",
            "gateway",
            "sensor",
            name="device_type_enum",
        ),
        nullable=False,
    )

    status: Mapped[bool] = mapped_column(
        SmallInteger,
        default=True,
    )

    firmware_version: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    last_online_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    latitude: Mapped[Decimal | None] = mapped_column(
        Numeric(10, 8),
        nullable=True,
    )

    longitude: Mapped[Decimal | None] = mapped_column(
        Numeric(11, 8),
        nullable=True,
    )

    is_active: Mapped[bool] = mapped_column(
        SmallInteger,
        default=True,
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

    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    device_users = relationship(
        "DeviceUser",
        back_populates="device",
        cascade="all, delete-orphan",
    )

    auth_modes = relationship(
        "AuthMode",
        back_populates="device",
        cascade="all, delete-orphan",
    )