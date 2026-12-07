from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

# Ruta absoluta a backend/.env: funciona se arranque desde la carpeta que sea
ENV_FILE = Path(__file__).resolve().parent.parent / ".env"


class Settings(BaseSettings):
    DATABASE_URL: str
    # firma los tokens: si es corta o se queda en CAMBIAR, la API no arranca
    SECRET_KEY: str = Field(min_length=32)
    ENCRYPTION_KEY: str
    CORS_ORIGINS: list[str] = ["http://localhost:3000"]
    ACCESS_TOKEN_MINUTES: int = 30

    # el .env también trae las variables POSTGRES_* que usa Docker
    model_config = SettingsConfigDict(env_file=ENV_FILE, extra="ignore")


settings = Settings()
