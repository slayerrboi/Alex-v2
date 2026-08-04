import asyncio

from app.memory.conversation import SYSTEM_PROMPT, ConversationMemory


class FakeRepo:
    async def recent(self, user_id: int, limit: int = 12):
        return []


def test_context_contains_system_and_prompt():
    context = asyncio.run(ConversationMemory(FakeRepo()).build_context(1, "Hello"))
    assert context == [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Hello"},
    ]
