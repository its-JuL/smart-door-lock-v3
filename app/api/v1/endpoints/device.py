from fastapi import APIRouter, Depends, status

from app.api.deps import get_device_service
from app.schemas.device import (
    DeviceCreate,
    DeviceUpdate,
    DeviceResponse,
)
from app.services.device_service import DeviceService

router = APIRouter(
    prefix="/devices",
    tags=["Devices"],
)

@router.get(
    "/",
    response_model=list[DeviceResponse],
)
def get_devices(
    service: DeviceService = Depends(get_device_service),
):
    return service.get_all_devices()

@router.get(
    "/{device_id}",
    response_model=DeviceResponse,
)
def get_device(
    device_id: int,
    service: DeviceService = Depends(get_device_service),
):
    return service.get_device_by_id(device_id)

@router.post(
    "/",
    response_model=DeviceResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_device(
    device: DeviceCreate,
    service: DeviceService = Depends(get_device_service),
):
    return service.create_device(device)

@router.put(
    "/{device_id}",
    response_model=DeviceResponse,
)
def update_device(
    device_id: int,
    device: DeviceUpdate,
    service: DeviceService = Depends(get_device_service),
):
    return service.update_device(
        device_id,
        device,
    )

@router.delete(
    "/{device_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_device(
    device_id: int,
    service: DeviceService = Depends(get_device_service),
):
    service.delete_device(device_id)

