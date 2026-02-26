from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.core.exceptions import Unauthorized

security = HTTPBearer()


def authenticate_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    token = credentials.credentials

    # Validate token here
    if token != "valid-token":
        raise Unauthorized("Invalid token or missing token.")

    return {"user_id": 1}
