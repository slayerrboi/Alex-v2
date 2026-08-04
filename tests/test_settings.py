from app.ai.openrouter import OpenRouterProvider


def test_openrouter_rejects_paid_models() -> None:
    try:
        OpenRouterProvider('key', 'openai/gpt-4o')
    except ValueError as exc:
        assert 'Only free' in str(exc)
    else:
        raise AssertionError('paid model accepted')
