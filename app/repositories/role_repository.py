from sqlalchemy.orm import Session

from app.models.role import Role
from app.schemas.role import RoleCreate, RoleUpdate


class RoleRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Role).all()

    def get_by_id(self, role_id: int):
        return (
            self.db.query(Role)
            .filter(Role.id == role_id)
            .first()
        )

    def get_by_name(self, name: str):
        return (
            self.db.query(Role)
            .filter(Role.name == name)
            .first()
        )

    def create(self, role: RoleCreate):
        db_role = Role(**role.model_dump())

        self.db.add(db_role)
        self.db.commit()
        self.db.refresh(db_role)

        return db_role

    def update(self, db_role: Role, role: RoleUpdate):
        update_data = role.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(db_role, key, value)

        self.db.commit()
        self.db.refresh(db_role)

        return db_role

    def delete(self, db_role: Role):
        self.db.delete(db_role)
        self.db.commit()