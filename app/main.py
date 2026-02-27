from dotenv import load_dotenv
from fastapi import FastAPI
from app.core.exceptions.handler import register_exception_handlers
from app.middlewares.logging import LoggingMiddleware
from app.routes.todo.route import router as todo_router
from app.routes.auth.route import router as auth_router


load_dotenv()

app = FastAPI(
    title="Python API Template",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(LoggingMiddleware)
register_exception_handlers(app)

app.include_router(todo_router, prefix="/api/v1")
app.include_router(auth_router, prefix="/api/v1")


@app.get("/")
def root():
    return {"message": "API is running 🚀"}
