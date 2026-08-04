import pytest
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from app.memory.conversation import ConversationMemory
from app.models import Base
from app.models.user import User


@pytest.mark.asyncio
async def test_memory_context_order() -> None:
    engine = create_async_engine('sqlite+aiosqlite:///:memory:')
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    session_factory = async_sessionmaker(engine, expire_on_commit=False)
    async with session_factory() as session:
        user = User(telegram_id=1, full_name='A')
        session.add(user)
        await session.flush()
        memory = ConversationMemory(session, max_messages=2)
        await memory.add(user.id, 'user', 'one')
        await memory.add(user.id, 'assistant', 'two')
        await memory.add(user.id, 'user', 'three')
        assert await memory.context(user.id) == [
            {'role': 'assistant', 'content': 'two'},
            {'role': 'user', 'content': 'three'},
        ]
    await engine.dispose()
