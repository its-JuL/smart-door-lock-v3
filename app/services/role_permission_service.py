from fastapi import HTTPException, status

from app.repositories.permission_repository import PermissionRepository
from app.repositories.role_permission_repository import RolePermissionRepository
from app.repositories.role_repository import RoleRepository


class RolePermissionService:
    def __init__(
        self,
        role_permission_repository: RolePermissionRepository,
        role_repository: RoleRepository,
        permission_repository: PermissionRepository,
    ):
        self.role_permission_repository = role_permission_repository
        self.role_repository = role_repository
        self.permission_repository = permission_repository

    def get_permissions_by_role(self, role_id: int):

        role = self.role_repository.get_by_id(role_id)

        if not role:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Role not found",
            )

        return self.role_permission_repository.get_permissions_by_role(
            role_id
        )

    def assign_permission(
        self,
        role_id: int,
        permission_id: int,
    ):

        role = self.role_repository.get_by_id(role_id)

        if not role:
            raise HTTPException(
                status_code=404,
                detail="Role not found",
            )

        permission = self.permission_repository.get_by_id(
            permission_id
        )

        if not permission:
            raise HTTPException(
                status_code=404,
                detail="Permission not found",
            )

        existing = self.role_permission_repository.get_role_permission(
            role_id,
            permission_id,
        )

        if existing:
            raise HTTPException(
                status_code=400,
                detail="Permission already assigned",
            )

        return self.role_permission_repository.assign_permission(
            role_id,
            permission_id,
        )

    def remove_permission(
        self,
        role_id: int,
        permission_id: int,
    ):

        relation = self.role_permission_repository.get_role_permission(
            role_id,
            permission_id,
        )

        if not relation:
            raise HTTPException(
                status_code=404,
                detail="Relationship not found",
            )

        self.role_permission_repository.remove_permission(
            relation
        )