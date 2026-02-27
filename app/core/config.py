import os
from dotenv import load_dotenv

load_dotenv()


class AppConfig:
    """Application configuration class."""

    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./app.db")
    SECRET_KEY: str = os.getenv("SECRET_KEY")
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    ALGORITHM: str = "HS256"
