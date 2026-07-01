"""
Config Settings
"""

from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Settings"""

    DB_USER: str = "username"
    DB_PASS: str = "password"
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "database"
    SQLALCHEMY_DATABASE_URI: str = ""
    TZ: str = "America/Mexico_City"
    VOCEADOR_API_KEY: str = ""
    VOCEADOR_ENDPOINT_URL: str = ""
    VOCEADOR_TIMEOUT: int = 60

    class Config:
        """Config"""

        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    """Get settings"""
    return Settings()
