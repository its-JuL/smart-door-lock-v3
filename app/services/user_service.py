from fastapi import HTTPException, status
from passlib.context import CryptContext

from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserUpdate


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class UserService:

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def get_all_users(self):
        return self.repository.get_all()

    def get_user_by_id(self, user_id: int):

        user = self.repository.get_by_id(user_id)

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        return user

    def create_user(self, user: UserCreate):

        existing = self.repository.get_by_email(user.email)

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already exists"
            )

        user.password = pwd_context.hash(user.password)

        return self.repository.create(user)

    def update_user(self, user_id: int, user: UserUpdate):

        db_user = self.get_user_by_id(user_id)

        if user.password:
            user.password = pwd_context.hash(user.password)

        return self.repository.update(db_user, user)

    def delete_user(self, user_id: int):

        db_user = self.get_user_by_id(user_id)

        self.repository.delete(db_user)