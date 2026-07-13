from fastapi import APIRouter, Depends, status

from app.api.deps import get_user_role_service
from app.schemas.role import RoleResponse
from app.schemas.user_role import AssignRoleRequest
from app.services.user_role_service import UserRoleService

router = APIRouter(
    prefix="/users",
    tags=["User Roles"],
)

@router.get(
    "/{user_id}/roles",
    response_model=list[RoleResponse],
)
def get_roles(
    user_id: int,
    service: UserRoleService = Depends(get_user_role_service),
):
    return service.get_roles_by_user(user_id)

@router.post(
    "/{user_id}/roles",
    status_code=status.HTTP_201_CREATED,
)
def assign_role(
    user_id: int,
    request: AssignRoleRequest,
    service: UserRoleService = Depends(get_user_role_service),
):
    return service.assign_role(
        user_id,
        request.role_id,
    )

@router.delete(
    "/{user_id}/roles/{role_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def remove_role(
    user_id: int,
    role_id: int,
    service: UserRoleService = Depends(get_user_role_service),
):
    service.remove_role(
        user_id,
        role_id,
    )