from fastapi import HTTPException, status

from app.repositories.device_repository import DeviceRepository
from app.schemas.device import DeviceCreate, DeviceUpdate


class DeviceService:

    def __init__(
        self,
        repository: DeviceRepository,
    ):
        self.repository = repository

    def get_all_devices(self):
        return self.repository.get_all()

    def get_device_by_id(
        self,
        device_id: int,
    ):

        device = self.repository.get_by_id(device_id)

        if not device:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Device not found",
            )

        return device

    def create_device(
        self,
        device: DeviceCreate,
    ):

        existing = self.repository.get_by_code(
            device.device_code
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Device code already exists",
            )

        return self.repository.create(device)

    def update_device(
        self,
        device_id: int,
        device: DeviceUpdate,
    ):

        db_device = self.get_device_by_id(
            device_id
        )

        if device.device_code:

            existing = self.repository.get_by_code(
                device.device_code
            )

            if existing and existing.id != device_id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Device code already exists",
                )

        return self.repository.update(
            db_device,
            device,
        )

    def delete_device(
        self,
        device_id: int,
    ):

        db_device = self.get_device_by_id(
            device_id
        )

        self.repository.delete(db_device)