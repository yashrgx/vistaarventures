# app/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.config import get_settings

settings = get_settings()

SQLALCHEMY_DATABASE_URL = settings.sqlalchemy_database_url

engine_kwargs: dict = {}
# SQLite needs a special flag for multithreading
if SQLALCHEMY_DATABASE_URL.startswith("sqlite"):
    engine_kwargs["connect_args"] = {"check_same_thread": False}

engine = create_engine(SQLALCHEMY_DATABASE_URL, **engine_kwargs)

# Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

# Base class for all ORM models
Base = declarative_base()


def init_db() -> None:
    """Create all tables (run this once on startup or manually in a script)."""
    # Import models inside function to avoid circular imports
    from app import models  # noqa: F401

    Base.metadata.create_all(bind=engine)