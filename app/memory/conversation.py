from typing import Protocol


class MessageLike(Protocol):
    role: str
    content: str


class MessageReader(Protocol):
    async def recent(self, user_id: int, limit: int = 12) -> list[MessageLike]: ...


SYSTEM_PROMPT = (
    "You are Alex v2, a concise, helpful Telegram AI assistant. Use Markdown when useful."
)


class ConversationMemory:
    def __init__(self, messages: MessageReader, window: int = 12) -> None:
        self.messages = messages
        self.window = window

    async def build_context(self, user_id: int, prompt: str) -> list[dict[str, str]]:
        history = await self.messages.recent(user_id, self.window)
        context = [{"role": "system", "content": SYSTEM_PROMPT}]
        context.extend({"role": msg.role, "content": msg.content} for msg in history)
        context.append({"role": "user", "content": prompt})
        return context
