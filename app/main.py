from fastapi import FastAPI
from app.core.exceptions.handler import register_exception_handlers
from app.api.v1.todo.route import router as todo_router


app = FastAPI(
    title="Python API Template",
    docs_url="/docs",
    redoc_url="/redoc",
)

register_exception_handlers(app)

app.include_router(todo_router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "API is running 🚀"}


