from datetime import datetime
from pydantic import BaseModel

class AssignDeviceUserRequest(BaseModel):
    user_id: int
    user_type: str
    access_start_at: datetime | None = None
    access_end_at: datetime | None = None
    is_active: bool = True