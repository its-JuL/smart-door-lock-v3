from fastapi import APIRouter, Depends, status

from app.api.deps import get_permission_service
from app.schemas.permission import (
    PermissionCreate,
    PermissionUpdate,
    PermissionResponse,
)
from app.services.permission_service import PermissionService

router = APIRouter(
    prefix="/permissions",
    tags=["Permissions"],
)

@router.get(
    "/",
    response_model=list[PermissionResponse],
)
def get_permissions(
    service: PermissionService = Depends(
        get_permission_service
    ),
):
    return service.get_all_permissions()

@router.get(
    "/{permission_id}",
    response_model=PermissionResponse,
)
def get_permission(
    permission_id: int,
    service: PermissionService = Depends(
        get_permission_service
    ),
):
    return service.get_permission_by_id(
        permission_id
    )

@router.post(
    "/",
    response_model=PermissionResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_permission(
    permission: PermissionCreate,
    service: PermissionService = Depends(
        get_permission_service
    ),
):
    return service.create_permission(permission)

@router.put(
    "/{permission_id}",
    response_model=PermissionResponse,
)
def update_permission(
    permission_id: int,
    permission: PermissionUpdate,
    service: PermissionService = Depends(
        get_permission_service
    ),
):
    return service.update_permission(
        permission_id,
        permission,
    )

@router.delete(
    "/{permission_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_permission(
    permission_id: int,
    service: PermissionService = Depends(
        get_permission_service
    ),
):
    service.delete_permission(permission_id)