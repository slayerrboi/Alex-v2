import pytest

from app.ai.openrouter import OpenRouterProvider


def test_openrouter_rejects_paid_model():
    with pytest.raises(ValueError):
        OpenRouterProvider("key", "https://openrouter.ai/api/v1", "paid/model")


def test_openrouter_accepts_free_model():
    provider = OpenRouterProvider("key", "https://openrouter.ai/api/v1", "vendor/model:free")
    assert provider.model == "vendor/model:free"
