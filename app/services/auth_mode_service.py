from fastapi import HTTPException, status

from app.repositories.auth_mode_repository import AuthModeRepository
from app.repositories.device_repository import DeviceRepository
from app.schemas.auth_mode import AuthModeCreate, AuthModeUpdate


class AuthModeService:

    def __init__(
        self,
        auth_mode_repository: AuthModeRepository,
        device_repository: DeviceRepository,
    ):
        self.auth_mode_repository = auth_mode_repository
        self.device_repository = device_repository

    def get_all_auth_modes(self):
        return self.auth_mode_repository.get_all()

    def get_auth_mode_by_id(self, auth_mode_id: int):
        auth_mode = self.auth_mode_repository.get_by_id(auth_mode_id)

        if not auth_mode:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Auth mode not found",
            )

        return auth_mode

    def create_auth_mode(self, auth_mode: AuthModeCreate):

        if not self.device_repository.get_by_id(auth_mode.device_id):
            raise HTTPException(
                status_code=404,
                detail="Device not found",
            )

        existing = self.auth_mode_repository.get_by_device_and_mode(
            auth_mode.device_id,
            auth_mode.auth_mode,
        )

        if existing:
            raise HTTPException(
                status_code=400,
                detail="Auth mode already exists for this device",
            )

        if auth_mode.max_attempt < 1:
            raise HTTPException(
                status_code=400,
                detail="Max attempt must be at least 1",
            )

        if auth_mode.lock_time_seconds < 0:
            raise HTTPException(
                status_code=400,
                detail="Lock time cannot be negative",
            )

        return self.auth_mode_repository.create(auth_mode)

    def update_auth_mode(
        self,
        auth_mode_id: int,
        auth_mode: AuthModeUpdate,
    ):

        db_auth_mode = self.get_auth_mode_by_id(auth_mode_id)

        return self.auth_mode_repository.update(
            db_auth_mode,
            auth_mode,
        )

    def delete_auth_mode(self, auth_mode_id: int):

        db_auth_mode = self.get_auth_mode_by_id(auth_mode_id)

        self.auth_mode_repository.delete(db_auth_mode)