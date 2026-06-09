"""Variables d'environnement — Dev A."""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql+asyncpg://archia:dev@localhost:5432/archia"
    redis_url: str = "redis://localhost:6379"
    qdrant_url: str = "http://localhost:6333"
    mistral_api_key: str = ""
    jwt_secret: str = "change-me"
    encryption_key: str = "change-me"

    class Config:
        env_file = ".env"


settings = Settings()
