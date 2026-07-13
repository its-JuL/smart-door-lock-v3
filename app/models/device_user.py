from datetime import datetime

from sqlalchemy import (
    BigInteger,
    ForeignKey,
    DateTime,
    TIMESTAMP,
    Enum,
    SmallInteger,
    func,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.core.database import Base


class DeviceUser(Base):
    __tablename__ = "device_users"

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

    user_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "users.id",
            ondelete="CASCADE",
            onupdate="CASCADE",
        ),
        nullable=False,
    )

    user_type: Mapped[str] = mapped_column(
        Enum(
            "owner",
            "admin",
            "member",
            "guest",
            name="device_user_type_enum",
        ),
        nullable=False,
    )

    access_start_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    access_end_at: Mapped[datetime | None] = mapped_column(
        DateTime,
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

    device = relationship(
        "Device",
        back_populates="device_users",
    )

    user = relationship(
        "User",
        back_populates="device_users",
    )