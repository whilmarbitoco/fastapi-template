from fastapi import APIRouter, Depends, Response, Cookie

from app.modules.auth.schema import LoginRequest, RegisterRequest
from app.modules.auth.service import AuthService
from app.routes.auth.dependencies import get_auth_service


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login")
def login(
    data: LoginRequest,
    response: Response,
    service: AuthService = Depends(get_auth_service),
):
    access_token, refresh_token, read_user = service.login(data)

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


@router.post("/refresh")
def refresh(
    response: Response,
    service: AuthService = Depends(get_auth_service),
    refresh_token: str = Cookie(None),
):
    new_access_token, new_refresh_token = service.refresh_token(refresh_token)

    response.set_cookie(
        key="refresh_token",
        value=new_refresh_token,
        httponly=True,
        samesite="none",
        secure=True,
    )

    return {"access_token": new_access_token}


@router.post("/logout")
def logout(response: Response):
    response.delete_cookie(key="refresh_token")
    return {"message": "Logout successful"}
