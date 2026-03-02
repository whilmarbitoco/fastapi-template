from fastapi import APIRouter, Depends, Response

from app.modules.auth.schema import LoginRequest, RegisterRequest
from app.modules.auth.service import AuthService
from app.routes.auth.dependencies import get_auth_service


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login")
def login(data: LoginRequest):
    return data


@router.post("/register")
def register(
    data: RegisterRequest,
    response: Response,
    service: AuthService = Depends(get_auth_service),
):
    access_token, refresh_token, read_user = service.register(data)

    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,
        samesite="none",
        secure=True,
    )

    return {
        "access_token": access_token,
        "user": read_user,
    }


@router.post("/logout")
def logout():
    return {"message": "Logout successful"}
