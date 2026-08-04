from app.ai.openrouter import OpenRouterProvider
from app.ai.providers import AIProvider
from app.config.settings import Settings


def build_ai_provider(settings: Settings) -> AIProvider:
    return OpenRouterProvider(
        settings.openrouter_api_key, settings.openrouter_base_url, settings.openrouter_model
    )
