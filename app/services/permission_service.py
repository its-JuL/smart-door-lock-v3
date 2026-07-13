from fastapi import HTTPException, status

from app.repositories.permission_repository import PermissionRepository
from app.schemas.permission import PermissionCreate, PermissionUpdate


class PermissionService:

    def __init__(
        self,
        repository: PermissionRepository,
    ):
        self.repository = repository

    def get_all_permissions(self):
        return self.repository.get_all()

    def get_permission_by_id(
        self,
        permission_id: int,
    ):

        permission = self.repository.get_by_id(
            permission_id
        )

        if not permission:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Permission not found",
            )

        return permission

    def create_permission(
        self,
        permission: PermissionCreate,
    ):

        existing = self.repository.get_by_name(
            permission.name
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Permission already exists",
            )

        return self.repository.create(permission)

    def update_permission(
        self,
        permission_id: int,
        permission: PermissionUpdate,
    ):

        db_permission = self.get_permission_by_id(
            permission_id
        )

        if permission.name:

            existing = self.repository.get_by_name(
                permission.name
            )

            if existing and existing.id != permission_id:

                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Permission already exists",
                )

        return self.repository.update(
            db_permission,
            permission,
        )

    def delete_permission(
        self,
        permission_id: int,
    ):

        db_permission = self.get_permission_by_id(
            permission_id
        )

        self.repository.delete(db_permission)