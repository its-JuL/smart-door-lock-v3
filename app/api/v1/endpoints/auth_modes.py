from fastapi import APIRouter, Depends, status

from app.api.deps import get_auth_mode_service
from app.schemas.auth_mode import (
    AuthModeCreate,
    AuthModeUpdate,
    AuthModeResponse,
)
from app.services.auth_mode_service import AuthModeService

router = APIRouter(
    prefix="/auth-modes",
    tags=["Auth Modes"],
)


@router.get(
    "/",
    response_model=list[AuthModeResponse],
)
def get_auth_modes(
    service: AuthModeService = Depends(get_auth_mode_service),
):
    return service.get_all_auth_modes()


@router.get(
    "/{auth_mode_id}",
    response_model=AuthModeResponse,
)
def get_auth_mode(
    auth_mode_id: int,
    service: AuthModeService = Depends(get_auth_mode_service),
):
    return service.get_auth_mode_by_id(auth_mode_id)


@router.post(
    "/",
    response_model=AuthModeResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_auth_mode(
    auth_mode: AuthModeCreate,
    service: AuthModeService = Depends(get_auth_mode_service),
):
    return service.create_auth_mode(auth_mode)


@router.put(
    "/{auth_mode_id}",
    response_model=AuthModeResponse,
)
def update_auth_mode(
    auth_mode_id: int,
    auth_mode: AuthModeUpdate,
    service: AuthModeService = Depends(get_auth_mode_service),
):
    return service.update_auth_mode(
        auth_mode_id,
        auth_mode,
    )


@router.delete(
    "/{auth_mode_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_auth_mode(
    auth_mode_id: int,
    service: AuthModeService = Depends(get_auth_mode_service),
):
    service.delete_auth_mode(auth_mode_id)