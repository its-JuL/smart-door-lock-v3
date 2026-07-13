from sqlalchemy.orm import Session

from app.models.auth_credential import AuthCredential
from app.schemas.auth_credential import (
    AuthCredentialCreate,
    AuthCredentialUpdate,
)


class AuthCredentialRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(AuthCredential).all()

    def get_by_id(self, credential_id: int):
        return (
            self.db.query(AuthCredential)
            .filter(AuthCredential.id == credential_id)
            .first()
        )

    def get_duplicate(
        self,
        auth_mode_id: int,
        credential_data: str,
    ):
        return (
            self.db.query(AuthCredential)
            .filter(
                AuthCredential.auth_mode_id == auth_mode_id,
                AuthCredential.credential_data == credential_data,
            )
            .first()
        )

    def clear_primary(
        self,
        auth_mode_id: int,
        user_id: int,
    ):
        (
            self.db.query(AuthCredential)
            .filter(
                AuthCredential.auth_mode_id == auth_mode_id,
                AuthCredential.user_id == user_id,
            )
            .update({"is_primary": False})
        )

    def create(self, credential: AuthCredentialCreate):

        db_credential = AuthCredential(
            **credential.model_dump()
        )

        self.db.add(db_credential)
        self.db.commit()
        self.db.refresh(db_credential)

        return db_credential

    def update(
        self,
        db_credential: AuthCredential,
        credential: AuthCredentialUpdate,
    ):

        update_data = credential.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(db_credential, key, value)

        self.db.commit()
        self.db.refresh(db_credential)

        return db_credential

    def delete(
        self,
        db_credential: AuthCredential,
    ):
        self.db.delete(db_credential)
        self.db.commit()