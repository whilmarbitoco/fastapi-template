from pydantic import BaseModel, PositiveInt


class TodoCreate(BaseModel):
    title: str
    description: str
    completed: bool = False


class TodoRead(BaseModel):
    id: PositiveInt
    title: str
    description: str
    completed: bool


class TodoUpdate(BaseModel):
    id: PositiveInt
    title: str | None = None
    description: str | None = None
    completed: bool = False


class TodoDelete(BaseModel):
    id: PositiveInt
