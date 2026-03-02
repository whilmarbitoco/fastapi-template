from app.core.database.models import User
from app.core.exceptions import Conflict
from app.modules.user.repository import UserRepository
from app.modules.user.schema import UserCreate


class UserService:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def get_user_by_email(self, email: str):
        return self.user_repository.get_by_email(email)

    def get_user_by_username(self, username: str):
        return self.user_repository.get_by_username(username)

    def create_user(self, user: UserCreate):
        existing_user = self.get_user_by_email(user.email)
        if existing_user:
            raise Conflict(message="Email already exists")

        new_user = User(**user.model_dump())
        return self.user_repository.create(new_user)
