from fastapi import HTTPException, status

from app.repositories.user_role_repository import UserRoleRepository
from app.repositories.user_repository import UserRepository
from app.repositories.role_repository import RoleRepository


class UserRoleService:
    def __init__(
        self,
        user_role_repository: UserRoleRepository,
        user_repository: UserRepository,
        role_repository: RoleRepository,
    ):
        self.user_role_repository = user_role_repository
        self.user_repository = user_repository
        self.role_repository = role_repository

    def get_roles_by_user(self, user_id: int):

        user = self.user_repository.get_by_id(user_id)

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        return self.user_role_repository.get_roles_by_user(user_id)

    def assign_role(self, user_id: int, role_id: int):

        user = self.user_repository.get_by_id(user_id)

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        role = self.role_repository.get_by_id(role_id)

        if not role:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Role not found"
            )

        existing = self.user_role_repository.get_user_role(
            user_id,
            role_id,
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User already has this role"
            )

        return self.user_role_repository.assign_role(
            user_id,
            role_id,
        )

    def remove_role(
        self,
        user_id: int,
        role_id: int,
    ):

        relation = self.user_role_repository.get_user_role(
            user_id,
            role_id,
        )

        if not relation:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Relationship not found"
            )

        self.user_role_repository.remove_role(relation)