from fastapi import Depends
from app.core.auth import authenticate_user
from app.core.exceptions import Unauthorized


def require_role(*allowed_roles: str):
    def role_checker(auth_data: tuple = Depends(authenticate_user)):
        email, role = auth_data
        if role not in allowed_roles:
            raise Unauthorized(f"Access denied. Required roles: {', '.join(allowed_roles)}")
        return email, role
    return role_checker


def require_admin(auth_data: tuple = Depends(authenticate_user)):
    email, role = auth_data
    if role != "admin":
        raise Unauthorized("Admin access required")
    return email, role


def require_user(auth_data: tuple = Depends(authenticate_user)):
    email, role = auth_data
    return email, role
