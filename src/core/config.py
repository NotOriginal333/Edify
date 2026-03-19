import os
from pydantic_settings import BaseSettings, SettingsConfigDict

APP_ENV = os.getenv("APP_ENV", "local")


class Settings(BaseSettings):
    APP_ENV: str = APP_ENV
    POSTGRES_URL: str
    REDIS_URL: str
    SECRET_KEY: str

    model_config = SettingsConfigDict(
        env_file=f".env.{APP_ENV}",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
