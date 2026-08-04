import json
from collections.abc import AsyncIterator
import httpx
from app.ai.providers import AIProvider

FREE_MODELS = {
    'meta-llama/llama-3.1-8b-instruct:free',
    'google/gemini-flash-1.5-8b:free',
    'mistralai/mistral-7b-instruct:free',
}


class OpenRouterProvider(AIProvider):
    def __init__(self, api_key: str, model: str) -> None:
        if not model.endswith(':free'):
            raise ValueError('Only free OpenRouter models are allowed; model must end with :free')
        self.api_key = api_key
        self.model = model
        self.client = httpx.AsyncClient(base_url='https://openrouter.ai/api/v1', timeout=60)

    async def stream_chat(self, messages: list[dict[str, str]]) -> AsyncIterator[str]:
        headers = {'Authorization': f'Bearer {self.api_key}', 'HTTP-Referer': 'https://railway.app'}
        payload = {'model': self.model, 'messages': messages, 'stream': True}
        async with self.client.stream('POST', '/chat/completions', headers=headers, json=payload) as resp:
            resp.raise_for_status()
            async for line in resp.aiter_lines():
                if not line.startswith('data: '):
                    continue
                data = line.removeprefix('data: ')
                if data == '[DONE]':
                    break
                chunk = json.loads(data)
                content = chunk.get('choices', [{}])[0].get('delta', {}).get('content')
                if content:
                    yield content

    async def transcribe_voice(self, data: bytes, filename: str) -> str:
        return 'Voice transcription provider is ready; configure a free-compatible transcription backend.'

    async def generate_image(self, prompt: str) -> str:
        return f'Image generation requested: {prompt}. Configure a free image backend URL here.'
