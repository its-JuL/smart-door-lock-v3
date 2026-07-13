from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AuthModeBase(BaseModel):
    device_id: int
    auth_mode: str
    name: str | None = None
    is_active: bool = True
    max_attempt: int = 5
    lock_time_seconds: int = 60


class AuthModeCreate(AuthModeBase):
    pass


class AuthModeUpdate(BaseModel):
    auth_mode: str | None = None
    name: str | None = None
    is_active: bool | None = None
    max_attempt: int | None = None
    lock_time_seconds: int | None = None


class AuthModeResponse(AuthModeBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)