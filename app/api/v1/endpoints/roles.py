from fastapi import APIRouter, Depends, status

from app.api.deps import get_role_service
from app.schemas.role import (
    RoleCreate,
    RoleUpdate,
    RoleResponse,
)
from app.services.role_service import RoleService

router = APIRouter(
    prefix="/roles",
    tags=["Roles"],
)

@router.get(
    "/",
    response_model=list[RoleResponse],
)
def get_roles(
    service: RoleService = Depends(get_role_service),
):
    return service.get_all_roles()

@router.get(
    "/{role_id}",
    response_model=RoleResponse,
)
def get_role(
    role_id: int,
    service: RoleService = Depends(get_role_service),
):
    return service.get_role_by_id(role_id)

@router.post(
    "/",
    response_model=RoleResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_role(
    role: RoleCreate,
    service: RoleService = Depends(get_role_service),
):
    return service.create_role(role)

@router.put(
    "/{role_id}",
    response_model=RoleResponse,
)
def update_role(
    role_id: int,
    role: RoleUpdate,
    service: RoleService = Depends(get_role_service),
):
    return service.update_role(role_id, role)

@router.delete(
    "/{role_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_role(
    role_id: int,
    service: RoleService = Depends(get_role_service),
):
    service.delete_role(role_id)  