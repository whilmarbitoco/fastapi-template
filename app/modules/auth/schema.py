from unittest.mock import Base

from pydantic import BaseModel, EmailStr, PositiveInt


class LoginRequest(BaseModel):
    email: str
    password: str


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    username: str
    role: str = "user"


class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
