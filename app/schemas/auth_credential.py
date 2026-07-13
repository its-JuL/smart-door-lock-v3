from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AuthCredentialBase(BaseModel):
    auth_mode_id: int
    user_id: int
    credential_data: str
    credential_name: str | None = None
    is_primary: bool = False
    status: bool = True


class AuthCredentialCreate(AuthCredentialBase):
    pass


class AuthCredentialUpdate(BaseModel):
    credential_data: str | None = None
    credential_name: str | None = None
    is_primary: bool | None = None
    status: bool | None = None


class AuthCredentialResponse(AuthCredentialBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)