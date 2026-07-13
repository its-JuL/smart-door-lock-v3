from fastapi import APIRouter, Depends, status

from app.api.deps import get_device_user_service
from app.schemas.device_user import AssignDeviceUserRequest
from app.schemas.user import UserResponse
from app.services.device_user_service import DeviceUserService

router = APIRouter(
    prefix="/devices",
    tags=["Device Users"],
)

@router.get(
    "/{device_id}/users",
    response_model=list[UserResponse],
)
def get_users(
    device_id: int,
    service: DeviceUserService = Depends(get_device_user_service),
):
    return service.get_users_by_device(device_id)

@router.post(
    "/{device_id}/users",
    status_code=status.HTTP_201_CREATED,
)
def assign_user(
    device_id: int,
    request: AssignDeviceUserRequest,
    service: DeviceUserService = Depends(get_device_user_service),
):
    return service.assign_user(
        device_id,
        request,
    )

@router.post(
    "/{device_id}/users",
    status_code=status.HTTP_201_CREATED,
)
def assign_user(
    device_id: int,
    request: AssignDeviceUserRequest,
    service: DeviceUserService = Depends(get_device_user_service),
):
    return service.assign_user(
        device_id,
        request,
    )

@router.delete(
    "/{device_id}/users/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def remove_user(
    device_id: int,
    user_id: int,
    service: DeviceUserService = Depends(get_device_user_service),
):
    service.remove_user(
        device_id,
        user_id,
    )