from sqlalchemy.orm import Session

from app.models.auth_mode import AuthMode
from app.schemas.auth_mode import (
    AuthModeCreate,
    AuthModeUpdate,
)


class AuthModeRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(AuthMode).all()

    def get_by_id(self, auth_mode_id: int):
        return (
            self.db.query(AuthMode)
            .filter(AuthMode.id == auth_mode_id)
            .first()
        )

    def get_by_device_and_mode(
        self,
        device_id: int,
        auth_mode: str,
    ):
        return (
            self.db.query(AuthMode)
            .filter(
                AuthMode.device_id == device_id,
                AuthMode.auth_mode == auth_mode,
            )
            .first()
        )

    def create(self, auth_mode: AuthModeCreate):

        db_auth_mode = AuthMode(
            **auth_mode.model_dump()
        )

        self.db.add(db_auth_mode)
        self.db.commit()
        self.db.refresh(db_auth_mode)

        return db_auth_mode

    def update(
        self,
        db_auth_mode: AuthMode,
        auth_mode: AuthModeUpdate,
    ):

        update_data = auth_mode.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(db_auth_mode, key, value)

        self.db.commit()
        self.db.refresh(db_auth_mode)

        return db_auth_mode

    def delete(
        self,
        db_auth_mode: AuthMode,
    ):

        self.db.delete(db_auth_mode)
        self.db.commit()