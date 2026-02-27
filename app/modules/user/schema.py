from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    username: str
    email: str
    hashed_password: str
    role: str = Field(..., pattern="^(user|admin)$")


class UserRead(BaseModel):
    id: int
    username: str
    email: str
    role: str
