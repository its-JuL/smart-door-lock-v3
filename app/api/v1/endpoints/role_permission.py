from fastapi import APIRouter, Depends, status

from app.api.deps import get_role_permission_service
from app.schemas.permission import PermissionResponse
from app.schemas.role_permission import AssignPermissionRequest
from app.services.role_permission_service import RolePermissionService

router = APIRouter(
    prefix="/roles",
    tags=["Role Permissions"],
)

@router.get(
    "/{role_id}/permissions",
    response_model=list[PermissionResponse],
)
def get_permissions(
    role_id: int,
    service: RolePermissionService = Depends(get_role_permission_service),
):
    return service.get_permissions_by_role(role_id)

@router.post(
    "/{role_id}/permissions",
    status_code=status.HTTP_201_CREATED,
)
def assign_permission(
    role_id: int,
    request: AssignPermissionRequest,
    service: RolePermissionService = Depends(get_role_permission_service),
):
    return service.assign_permission(
        role_id,
        request.permission_id,
    )

@router.delete(
    "/{role_id}/permissions/{permission_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def remove_permission(
    role_id: int,
    permission_id: int,
    service: RolePermissionService = Depends(get_role_permission_service),
):
    service.remove_permission(
        role_id,
        permission_id,
    )