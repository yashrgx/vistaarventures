# app/config.py
from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application configuration."""

    app_name: str = "Vistaar Ventures"
    # Default DB: local SQLite file in project root
    sqlalchemy_database_url: str = "sqlite:///./vistaarventures.db"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    """Cached settings instance so we don't recreate it on every call."""
    return Settings()
