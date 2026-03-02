from pydantic import BaseModel, Field, ConfigDict


class UserCreate(BaseModel):
    username: str
    email: str
    hashed_password: str
    role: str = Field(..., pattern="^(user|admin)$")


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    username: str
    email: str
    role: str
