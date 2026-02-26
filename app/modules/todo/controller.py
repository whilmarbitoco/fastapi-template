from app.core.exceptions import NotFound
from app.modules.todo.schema import TodoCreate, TodoRead


class TodoController:
    def __init__(self, todos: list[TodoRead] | None = None):
        self.todos: list[TodoRead] = todos or []

    def get_todos(self) -> list[TodoRead]:
        return self.todos

    def get_todo(self, todo_id: int) -> TodoRead:
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        raise NotFound(f"Todo with id {todo_id} not found")

    def create_todo(self, todo: TodoCreate) -> TodoRead:
        new_todo = TodoRead(id=len(self.todos) + 1, **todo.model_dump())
        self.todos.append(new_todo)
        return new_todo
