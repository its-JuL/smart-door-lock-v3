from sqlalchemy.orm import Session

from app.models.permission import Permission
from app.models.role_permission import RolePermission

class RolePermissionRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_permissions_by_role(self, role_id: int):

        return (
            self.db.query(Permission)
            .join(
                RolePermission,
                Permission.id == RolePermission.permission_id,
            )
            .filter(RolePermission.role_id == role_id)
            .all()
        )

    def get_role_permission(
        self,
        role_id: int,
        permission_id: int,
    ):

        return (
            self.db.query(RolePermission)
            .filter(
                RolePermission.role_id == role_id,
                RolePermission.permission_id == permission_id,
            )
            .first()
        )

    def assign_permission(
        self,
        role_id: int,
        permission_id: int,
    ):

        relation = RolePermission(
            role_id=role_id,
            permission_id=permission_id,
        )

        self.db.add(relation)
        self.db.commit()
        self.db.refresh(relation)

        return relation

    def remove_permission(
        self,
        relation: RolePermission,
    ):

        self.db.delete(relation)
        self.db.commit()