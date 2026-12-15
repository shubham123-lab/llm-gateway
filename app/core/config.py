from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    gemini_api_key: str = ""
    primary_model: str = "gemini-3.5-flash"
    fallback_model: str = "gemini-3.5-flash-lite"
    db_url: str = "sqlite:///gateway.db"
    retry_times: int = 3
    retry_delay: float = 1.0
    max_concurrency: int = 3
    log_level: str = "INFO"


settings = Settings()