from sqlalchemy.orm import Session

from app.models.permission import Permission
from app.schemas.permission import PermissionCreate, PermissionUpdate


class PermissionRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Permission).all()

    def get_by_id(self, permission_id: int):
        return (
            self.db.query(Permission)
            .filter(Permission.id == permission_id)
            .first()
        )

    def get_by_name(self, name: str):
        return (
            self.db.query(Permission)
            .filter(Permission.name == name)
            .first()
        )

    def create(self, permission: PermissionCreate):

        db_permission = Permission(
            **permission.model_dump()
        )

        self.db.add(db_permission)
        self.db.commit()
        self.db.refresh(db_permission)

        return db_permission

    def update(
        self,
        db_permission: Permission,
        permission: PermissionUpdate,
    ):

        update_data = permission.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(db_permission, key, value)

        self.db.commit()
        self.db.refresh(db_permission)

        return db_permission

    def delete(
        self,
        db_permission: Permission,
    ):
        self.db.delete(db_permission)
        self.db.commit()