from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# Ruta absoluta a backend/.env: funciona se arranque desde la carpeta que sea
ENV_FILE = Path(__file__).resolve().parent.parent / ".env"


class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ENCRYPTION_KEY: str
    CORS_ORIGINS: list[str] = ["http://localhost:3000"]

    # el .env también trae las variables POSTGRES_* que usa Docker
    model_config = SettingsConfigDict(env_file=ENV_FILE, extra="ignore")


settings = Settings()
