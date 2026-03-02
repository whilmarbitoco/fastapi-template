from app.core.database import get_db
from app.core.database.models import Todo


class TodoRepository:
    def __init__(self):
        self.db = get_db()

    def get_all(self):
        return self.db.query(Todo).all()

    def get(self, todo_id: int):
        return self.db.query(Todo).filter(Todo.id == todo_id).first()

    def create(self, todo: Todo):
        self.db.add(todo)
        self.db.commit()
        self.db.refresh(todo)
        return todo
