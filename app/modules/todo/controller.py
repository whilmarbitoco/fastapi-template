from app.core.exceptions import NotFound


class TodoController:
    todos = []

    def __init__(self, todos=None):
        if todos is not None:
            self.todos = todos

    def get_todos(self):
        return self.todos

    def get_todo(self, todo_id: int):
        for todo in self.todos:
            if todo["id"] == todo_id:
                return todo
        raise NotFound(f"Todo with id {todo_id} not found")

    def create_todo(self, todo):
        new_id = max([todo["id"] for todo in self.todos]) + 1 if self.todos else 1
        todo["id"] = new_id
        self.todos.append(todo)
        return todo
