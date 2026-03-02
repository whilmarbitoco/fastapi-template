from fastapi import Depends
from sqlalchemy.orm import Session
from app.core.container import get_db
from app.modules.todo.repository import TodoRepository
from app.modules.todo.service import TodoService


def get_todo_repository(db: Session = Depends(get_db)) -> TodoRepository:
    return TodoRepository(db)


def get_todo_service(
    todo_repository: TodoRepository = Depends(get_todo_repository),
) -> TodoService:
    return TodoService(todo_repository)
