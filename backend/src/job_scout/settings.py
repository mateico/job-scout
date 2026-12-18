from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "sqlite:///./data/job_scout.db"
    log_level: str = "INFO"
    anthropic_api_key: str | None = None
    cors_origins: list[str] = ["http://localhost:3000"]
    greenhouse_board_tokens: list[str] = []


settings = Settings()
