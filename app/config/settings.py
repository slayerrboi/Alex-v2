from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    bot_token: str = Field(..., alias="BOT_TOKEN")
    openrouter_api_key: str = Field(..., alias="OPENROUTER_API_KEY")
    openrouter_base_url: str = Field("https://openrouter.ai/api/v1", alias="OPENROUTER_BASE_URL")
    openrouter_model: str = Field("mistralai/mistral-7b-instruct:free", alias="OPENROUTER_MODEL")
    database_url: str = Field("sqlite+aiosqlite:///./alex.db", alias="DATABASE_URL")
    admin_ids: str = Field("", alias="ADMIN_IDS")
    rate_limit_messages: int = Field(20, alias="RATE_LIMIT_MESSAGES")
    rate_limit_window_seconds: int = Field(60, alias="RATE_LIMIT_WINDOW_SECONDS")
    log_level: str = Field("INFO", alias="LOG_LEVEL")

    @property
    def admin_id_set(self) -> set[int]:
        return {int(item.strip()) for item in self.admin_ids.split(",") if item.strip().isdigit()}


@lru_cache
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]
