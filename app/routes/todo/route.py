from fastapi import APIRouter, Depends
from app.modules.todo.controller import TodoController
from app.modules.todo.schema import TodoCreate

router = APIRouter(prefix="/todos", tags=["todos"])


def get_controller():
    # Mock dependency injection for the controller, in a real application this could be more complex
    return TodoController(
        todos=[
            {
                "id": 1,
                "title": "Buy groceries",
                "description": "Milk, Bread, Eggs, Butter",
                "completed": False,
            }
        ]
    )


@router.get("/")
def index(controller: TodoController = Depends(get_controller)):
    return controller.get_todos()


@router.get("/{todo_id}")
def show(todo_id: int, controller: TodoController = Depends(get_controller)):
    return controller.get_todo(todo_id)


@router.post("/")
def create(todo: TodoCreate, controller: TodoController = Depends(get_controller)):
    return controller.create_todo(todo)
