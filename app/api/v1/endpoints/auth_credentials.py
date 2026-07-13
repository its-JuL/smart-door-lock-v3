from fastapi import APIRouter, Depends, status

from app.api.deps import get_auth_credential_service
from app.schemas.auth_credential import (
    AuthCredentialCreate,
    AuthCredentialUpdate,
    AuthCredentialResponse,
)
from app.services.auth_credential_service import AuthCredentialService

router = APIRouter(
    prefix="/auth-credentials",
    tags=["Auth Credentials"],
)


@router.get(
    "/",
    response_model=list[AuthCredentialResponse],
)
def get_credentials(
    service: AuthCredentialService = Depends(
        get_auth_credential_service
    ),
):
    return service.get_all_credentials()


@router.get(
    "/{credential_id}",
    response_model=AuthCredentialResponse,
)
def get_credential(
    credential_id: int,
    service: AuthCredentialService = Depends(
        get_auth_credential_service
    ),
):
    return service.get_credential_by_id(
        credential_id
    )


@router.post(
    "/",
    response_model=AuthCredentialResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_credential(
    credential: AuthCredentialCreate,
    service: AuthCredentialService = Depends(
        get_auth_credential_service
    ),
):
    return service.create_credential(
        credential
    )


@router.put(
    "/{credential_id}",
    response_model=AuthCredentialResponse,
)
def update_credential(
    credential_id: int,
    credential: AuthCredentialUpdate,
    service: AuthCredentialService = Depends(
        get_auth_credential_service
    ),
):
    return service.update_credential(
        credential_id,
        credential,
    )


@router.delete(
    "/{credential_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_credential(
    credential_id: int,
    service: AuthCredentialService = Depends(
        get_auth_credential_service
    ),
):
    service.delete_credential(
        credential_id
    )