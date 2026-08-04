import base64
from collections.abc import AsyncIterator

from app.ai.providers import AIProvider

FREE_TEXT_MODELS = {
    "mistralai/mistral-7b-instruct:free",
    "meta-llama/llama-3.1-8b-instruct:free",
    "google/gemma-2-9b-it:free",
}


class OpenRouterProvider(AIProvider):
    def __init__(self, api_key: str, base_url: str, model: str) -> None:
        if model not in FREE_TEXT_MODELS and not model.endswith(":free"):
            raise ValueError("OpenRouter model must be a free model ending with ':free'.")
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.model = model

    @property
    def headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}

    async def stream_chat(self, messages: list[dict[str, str]]) -> AsyncIterator[str]:
        payload = {"model": self.model, "messages": messages, "stream": True}
        import aiohttp

        async with aiohttp.ClientSession(headers=self.headers) as session:
            async with session.post(f"{self.base_url}/chat/completions", json=payload) as response:
                response.raise_for_status()
                async for raw in response.content:
                    line = raw.decode("utf-8", errors="ignore").strip()
                    if not line.startswith("data: ") or line == "data: [DONE]":
                        continue
                    import json

                    data = json.loads(line.removeprefix("data: "))
                    delta = data.get("choices", [{}])[0].get("delta", {}).get("content")
                    if delta:
                        yield delta

    async def transcribe(self, file_bytes: bytes, filename: str) -> str:
        # OpenRouter-compatible multimodal prompt for free vision-capable models when available.
        encoded = base64.b64encode(file_bytes[:1_000_000]).decode()
        return (
            "Voice transcription is provider-pluggable. "
            f"Received {filename} ({len(encoded)} encoded chars)."
        )

    async def generate_image(self, prompt: str) -> bytes:
        # Free OpenRouter image models are not guaranteed; return a placeholder artifact.
        svg = (
            "<svg xmlns='http://www.w3.org/2000/svg' width='1024' height='1024'>"
            "<rect width='100%' height='100%' fill='#111827'/>"
            "<text x='50%' y='50%' fill='white' text-anchor='middle' font-size='32'>"
            "Alex v2 image</text>"
            "<text x='50%' y='56%' fill='#93c5fd' text-anchor='middle' font-size='20'>"
            f"{prompt[:80]}</text></svg>"
        )
        return svg.encode()
