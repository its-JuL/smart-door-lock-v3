from fastapi import HTTPException, status

from app.repositories.device_repository import DeviceRepository
from app.repositories.device_user_repository import DeviceUserRepository
from app.repositories.user_repository import UserRepository


class DeviceUserService:

    def __init__(
        self,
        device_user_repository: DeviceUserRepository,
        device_repository: DeviceRepository,
        user_repository: UserRepository,
    ):
        self.device_user_repository = device_user_repository
        self.device_repository = device_repository
        self.user_repository = user_repository

    def get_users_by_device(self, device_id: int):

        if not self.device_repository.get_by_id(device_id):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Device not found",
            )

        return self.device_user_repository.get_users_by_device(device_id)

    def assign_user(self, device_id: int, request):

        if not self.device_repository.get_by_id(device_id):
            raise HTTPException(
                status_code=404,
                detail="Device not found",
            )

        if not self.user_repository.get_by_id(request.user_id):
            raise HTTPException(
                status_code=404,
                detail="User not found",
            )

        existing = self.device_user_repository.get_device_user(
            device_id,
            request.user_id,
        )

        if existing:
            raise HTTPException(
                status_code=400,
                detail="User already assigned",
            )

        return self.device_user_repository.assign_user(
            device_id,
            request,
        )

    def remove_user(
        self,
        device_id: int,
        user_id: int,
    ):

        relation = self.device_user_repository.get_device_user(
            device_id,
            user_id,
        )

        if not relation:
            raise HTTPException(
                status_code=404,
                detail="Relationship not found",
            )

        self.device_user_repository.remove_user(relation)