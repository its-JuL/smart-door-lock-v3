from fastapi import HTTPException, status

from app.repositories.role_repository import RoleRepository
from app.schemas.role import RoleCreate, RoleUpdate


class RoleService:

    def __init__(self, repository: RoleRepository):
        self.repository = repository

    def get_all_roles(self):
        return self.repository.get_all()

    def get_role_by_id(self, role_id: int):
        role = self.repository.get_by_id(role_id)

        if not role:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Role not found"
            )

        return role

    def create_role(self, role: RoleCreate):

        existing = self.repository.get_by_name(role.name)

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Role already exists"
            )

        return self.repository.create(role)

    def update_role(self, role_id: int, role: RoleUpdate):

        db_role = self.get_role_by_id(role_id)

        if role.name:

            existing = self.repository.get_by_name(role.name)

            if existing and existing.id != role_id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Role already exists"
                )

        return self.repository.update(db_role, role)

    def delete_role(self, role_id: int):

        db_role = self.get_role_by_id(role_id)

        self.repository.delete(db_role)