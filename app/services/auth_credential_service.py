import re

from fastapi import HTTPException, status

from app.repositories.auth_credential_repository import AuthCredentialRepository
from app.repositories.auth_mode_repository import AuthModeRepository
from app.repositories.user_repository import UserRepository
from app.schemas.auth_credential import (
    AuthCredentialCreate,
    AuthCredentialUpdate,
)


class AuthCredentialService:

    def __init__(
        self,
        credential_repository: AuthCredentialRepository,
        auth_mode_repository: AuthModeRepository,
        user_repository: UserRepository,
    ):
        self.credential_repository = credential_repository
        self.auth_mode_repository = auth_mode_repository
        self.user_repository = user_repository

    def get_all_credentials(self):
        return self.credential_repository.get_all()

    def get_credential_by_id(self, credential_id: int):

        credential = self.credential_repository.get_by_id(
            credential_id
        )

        if not credential:
            raise HTTPException(
                status_code=404,
                detail="Credential not found",
            )

        return credential

    def create_credential(
        self,
        credential: AuthCredentialCreate,
    ):

        auth_mode = self.auth_mode_repository.get_by_id(
            credential.auth_mode_id
        )

        if not auth_mode:
            raise HTTPException(
                status_code=404,
                detail="Auth mode not found",
            )

        if not self.user_repository.get_by_id(
            credential.user_id
        ):
            raise HTTPException(
                status_code=404,
                detail="User not found",
            )

        self.__validate(
            auth_mode.auth_mode,
            credential.credential_data,
        )

        duplicate = self.credential_repository.get_duplicate(
            credential.auth_mode_id,
            credential.credential_data,
        )

        if duplicate:
            raise HTTPException(
                status_code=400,
                detail="Credential already exists",
            )

        if credential.is_primary:
            self.credential_repository.clear_primary(
                credential.auth_mode_id,
                credential.user_id,
            )

        return self.credential_repository.create(
            credential
        )

    def update_credential(
        self,
        credential_id: int,
        credential: AuthCredentialUpdate,
    ):

        db_credential = self.get_credential_by_id(
            credential_id
        )

        if credential.credential_data:

            auth_mode = self.auth_mode_repository.get_by_id(
                db_credential.auth_mode_id
            )

            self.__validate(
                auth_mode.auth_mode,
                credential.credential_data,
            )

        if credential.is_primary:

            self.credential_repository.clear_primary(
                db_credential.auth_mode_id,
                db_credential.user_id,
            )

        return self.credential_repository.update(
            db_credential,
            credential,
        )

    def delete_credential(
        self,
        credential_id: int,
    ):

        credential = self.get_credential_by_id(
            credential_id
        )

        self.credential_repository.delete(
            credential
        )

    def __validate(
        self,
        auth_mode: str,
        credential: str,
    ):

        if auth_mode == "pin":
            if not re.fullmatch(r"\d{4}", credential):
                raise HTTPException(
                    status_code=400,
                    detail="PIN must contain exactly 4 digits",
                )

        elif auth_mode == "password":
            if len(credential) < 8:
                raise HTTPException(
                    status_code=400,
                    detail="Password must be at least 8 characters",
                )

        elif auth_mode == "rfid":
            if not re.fullmatch(r"[A-Fa-f0-9]+", credential):
                raise HTTPException(
                    status_code=400,
                    detail="Invalid RFID UID",
                )

        elif auth_mode == "fingerprint":
            if not credential.isdigit():
                raise HTTPException(
                    status_code=400,
                    detail="Fingerprint ID must be numeric",
                )