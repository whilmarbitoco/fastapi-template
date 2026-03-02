from app.core.auth import generate_access_token, generate_refresh_token
from app.core.exceptions import NotFound, Unauthorized
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, InvalidHash

from app.modules.auth.schema import LoginRequest, RegisterRequest
from app.modules.user.schema import UserCreate, UserRead
from app.modules.user.service import UserService


class AuthService:
    def __init__(self, user_service: UserService):
        self.user_service = user_service

        self.pwd_hasher = PasswordHasher(
            time_cost=3,
            memory_cost=65536,
            parallelism=4,
        )

    def encrypt_password(self, password: str) -> str:
        return self.pwd_hasher.hash(password)

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        try:
            return self.pwd_hasher.verify(hashed_password, plain_password)
        except (VerifyMismatchError, InvalidHash):
            return False

    def login(self, data: LoginRequest):
        user = self.user_service.get_user_by_email(data.email)

        if not user:
            raise NotFound(message="Email not found")

        if not self.verify_password(data.password, user.hashed_password):
            raise Unauthorized(message="Invalid username or password")

        access_token = generate_access_token(user.email, user.role)
        refresh_token = generate_refresh_token(user.email, user.role)
        read_user = UserRead.model_validate(user)

        return access_token, refresh_token, read_user

    def register(self, data: RegisterRequest):
        hashed_password = self.encrypt_password(data.password)

        user_create = UserCreate(
            **data.model_dump(exclude={"password"}),
            hashed_password=hashed_password,
        )

        new_user = self.user_service.create_user(user_create)
        access_token = generate_access_token(new_user.email, new_user.role)
        refresh_token = generate_refresh_token(new_user.email, new_user.role)
        read_user = UserRead.model_validate(new_user)

        return access_token, refresh_token, read_user

    def refresh_token(self, refresh_token: str):
        from app.core.auth import verify_refresh_token

        email, role = verify_refresh_token(refresh_token)

        new_access_token = generate_access_token(email, role)
        new_refresh_token = generate_refresh_token(email, role)

        return new_access_token, new_refresh_token
