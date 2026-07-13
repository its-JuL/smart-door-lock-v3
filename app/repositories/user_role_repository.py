from sqlalchemy.orm import Session

from app.models.user_role import UserRole
from app.models.role import Role


class UserRoleRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_roles_by_user(self, user_id: int):
        return (
            self.db.query(Role)
            .join(UserRole, Role.id == UserRole.role_id)
            .filter(UserRole.user_id == user_id)
            .all()
        )

    def get_user_role(self, user_id: int, role_id: int):
        return (
            self.db.query(UserRole)
            .filter(
                UserRole.user_id == user_id,
                UserRole.role_id == role_id,
            )
            .first()
        )

    def assign_role(self, user_id: int, role_id: int):
        user_role = UserRole(
            user_id=user_id,
            role_id=role_id,
        )

        self.db.add(user_role)
        self.db.commit()
        self.db.refresh(user_role)

        return user_role

    def remove_role(self, user_role: UserRole):
        self.db.delete(user_role)
        self.db.commit()

    def exists(self, user_id: int, role_id: int) -> bool:
        return (
            self.db.query(UserRole)
            .filter(
                UserRole.user_id == user_id,
                UserRole.role_id == role_id,
            )
            .first()
            is not None
        )