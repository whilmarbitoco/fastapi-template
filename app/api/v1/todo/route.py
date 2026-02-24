from fastapi import APIRouter, Depends, HTTPException
from app.core.exceptions import NotFound, InternalServerError

router = APIRouter()

todos = [
    {"id": 1, "task": "Buy groceries"},
    {"id": 2, "task": "Clean the house"},
]

@router.get("/todos")
def get_todos():
    raise InternalServerError("Failed to retrieve todos.")
    return {"todos": todos}


@router.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    todo = next((todo for todo in todos if todo["id"] == todo_id), None)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"todo": todo}

@router.post("/todos")
def create_todo(task: str):
    new_id = max(todo["id"] for todo in todos) + 1
    new_todo = {"id": new_id, "task": task}
    todos.append(new_todo)
    return {"todo": new_todo}