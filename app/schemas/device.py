from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class DeviceBase(BaseModel):
    device_code: str
    device_name: str
    location: str | None = None
    device_type: str
    status: bool = True
    firmware_version: str | None = None
    last_online_at: datetime | None = None
    latitude: Decimal | None = None
    longitude: Decimal | None = None
    is_active: bool = True

class DeviceCreate(DeviceBase):
    pass

class DeviceUpdate(BaseModel):
    device_code: str | None = None
    device_name: str | None = None
    location: str | None = None
    device_type: str | None = None
    status: bool | None = None
    firmware_version: str | None = None
    last_online_at: datetime | None = None
    latitude: Decimal | None = None
    longitude: Decimal | None = None
    is_active: bool | None = None

class DeviceResponse(DeviceBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)