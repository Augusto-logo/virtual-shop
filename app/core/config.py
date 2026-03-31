from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    project_name: str = "Virtual Shop API"
    project_description: str = (
        "API REST para estudos com FastAPI em endpoints e Django ORM para dados e migrations."
    )
    version: str = "0.1.0"
    api_v1_prefix: str = "/api/v1"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


settings = Settings()
