# app/deps.py
from collections.abc import Generator

from sqlalchemy.orm import Session

from app.config import get_settings, Settings
from app.database import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """Provide a database session per request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_app_settings() -> Settings:
    """Expose app settings as a dependency if needed."""
    return get_settings()