from sqlalchemy.orm import Session

from app.models.device_user import DeviceUser
from app.models.user import User


class DeviceUserRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_users_by_device(self, device_id: int):
        return (
            self.db.query(User)
            .join(DeviceUser, User.id == DeviceUser.user_id)
            .filter(DeviceUser.device_id == device_id)
            .all()
        )

    def get_device_user(
        self,
        device_id: int,
        user_id: int,
    ):
        return (
            self.db.query(DeviceUser)
            .filter(
                DeviceUser.device_id == device_id,
                DeviceUser.user_id == user_id,
            )
            .first()
        )

    def assign_user(
        self,
        device_id: int,
        request,
    ):
        relation = DeviceUser(
            device_id=device_id,
            user_id=request.user_id,
            user_type=request.user_type,
            access_start_at=request.access_start_at,
            access_end_at=request.access_end_at,
            is_active=request.is_active,
        )

        self.db.add(relation)
        self.db.commit()
        self.db.refresh(relation)

        return relation

    def remove_user(
        self,
        relation: DeviceUser,
    ):
        self.db.delete(relation)
        self.db.commit()