from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr


class UserBase(BaseModel):
    name: str
    email: EmailStr
    phone: str | None = None
    avatar: str | None = None
    status: bool = True


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    phone: str | None = None
    password: str | None = None
    avatar: str | None = None
    status: bool | None = None
    email_verified_at: datetime | None = None
    last_login_at: datetime | None = None
    deleted_at: datetime | None = None


class UserResponse(UserBase):
    id: int
    email_verified_at: datetime | None = None
    last_login_at: datetime | None = None
    created_at: datetime
    updated_at: datetime
    deleted_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)