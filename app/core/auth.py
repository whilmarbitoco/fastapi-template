from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from datetime import datetime, timedelta
from app.core.config import config as AppConfig
import jwt

from app.core.exceptions import Unauthorized

security = HTTPBearer()


def authenticate_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    token = credentials.credentials
    try:
        payload = jwt.decode(
            token, AppConfig.SECRET_KEY, algorithms=[AppConfig.ALGORITHM]
        )
        email: str = payload.get("sub")
        role: str = payload.get("role")
        token_type: str = payload.get("type")
        if email is None or role is None or token_type != "access":
            raise Unauthorized("Invalid token")
        return email, role
    except jwt.PyJWTError:
        raise Unauthorized("Invalid token")


def verify_refresh_token(token: str):
    try:
        payload = jwt.decode(
            token, AppConfig.SECRET_KEY, algorithms=[AppConfig.ALGORITHM]
        )
        email: str = payload.get("sub")
        role: str = payload.get("role")
        token_type: str = payload.get("type")
        if email is None or role is None or token_type != "refresh":
            raise Unauthorized("Invalid refresh token")
        return email, role
    except jwt.PyJWTError:
        raise Unauthorized("Invalid refresh token")


def generate_access_token(email: str, role: str) -> str:
    expire = datetime.now() + timedelta(minutes=15)
    payload = {
        "sub": email,
        "role": role,
        "type": "access",
        "exp": expire,
    }
    return jwt.encode(payload, AppConfig.SECRET_KEY, algorithm=AppConfig.ALGORITHM)


def generate_refresh_token(email: str, role: str) -> str:
    expire = datetime.now() + timedelta(days=7)
    payload = {
        "sub": email,
        "role": role,
        "type": "refresh",
        "exp": expire,
    }
    return jwt.encode(payload, AppConfig.SECRET_KEY, algorithm=AppConfig.ALGORITHM)
