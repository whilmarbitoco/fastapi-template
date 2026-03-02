from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.core.config import config as AppConfig


engine = create_engine(
    AppConfig.DATABASE_URL,
    echo=AppConfig.ENVIRONMENT == "development",
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)
