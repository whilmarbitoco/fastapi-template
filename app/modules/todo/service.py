from app.core.database.models import Todo
from app.modules.todo.repository import TodoRepository
from app.modules.todo.schema import TodoCreate


class TodoService:
    def __init__(self, todo_repository: TodoRepository):
        self.todo_repository = todo_repository

    def get_todos(self):
        return self.todo_repository.get_all()

    def get_todo(self, todo_id: int):
        return self.todo_repository.get(todo_id)

    def create_todo(self, todo: TodoCreate) -> Todo:
        todo_new = Todo(**todo.model_dump())
        return self.todo_repository.create(todo_new)
