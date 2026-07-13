from datetime import datetime

from sqlalchemy import (
    BigInteger,
    ForeignKey,
    String,
    Text,
    SmallInteger,
    TIMESTAMP,
    func,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.core.database import Base


class AuthCredential(Base):
    __tablename__ = "auth_credentials"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
    )

    auth_mode_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "auth_modes.id",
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

    credential_data: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    credential_name: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    is_primary: Mapped[bool] = mapped_column(
        SmallInteger,
        default=False,
    )

    status: Mapped[bool] = mapped_column(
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

    auth_mode = relationship(
        "AuthMode",
        back_populates="auth_credentials",
    )

    user = relationship(
        "User",
        back_populates="auth_credentials",
    )