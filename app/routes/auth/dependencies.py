from fastapi import Depends

from app.modules.auth.service import AuthService
from app.modules.user.service import UserService
from app.routes.user.dependencies import get_user_service


def get_auth_service(
    user_service: UserService = Depends(get_user_service),
) -> AuthService:
    return AuthService(user_service)
