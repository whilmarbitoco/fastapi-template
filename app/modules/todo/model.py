from sqlalchemy import String, Integer, desc
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database.model import Base


class Todo(Base):
    __tablename__ = "todos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(String(1024), nullable=True)
    completed: Mapped[bool] = mapped_column(default=False)
