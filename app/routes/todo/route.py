from fastapi import APIRouter, Depends
from app.core.exceptions import NotFound

from app.modules.todo.schema import TodoCreate, TodoRead
from app.modules.todo.service import TodoService
from app.routes.todo.dependencies import get_todo_service

router = APIRouter(prefix="/todos", tags=["todos"])


@router.get("/", response_model=list[TodoRead])
def index(service: TodoService = Depends(get_todo_service)):
    return service.get_todos()


@router.get("/{todo_id}", response_model=TodoRead)
def show(todo_id: int, service: TodoService = Depends(get_todo_service)):
    todo = service.get_todo(todo_id)
    if not todo:
        raise NotFound(f"Todo with id {todo_id} not found")
    return todo


@router.post("/", response_model=TodoRead)
def create(todo: TodoCreate, service: TodoService = Depends(get_todo_service)):
    return service.create_todo(todo)
