# Alex v2 — Telegram AI Assistant

Alex v2 is a production-oriented Telegram assistant built with Python 3.12, aiogram 3, SQLAlchemy 2, Alembic, OpenRouter, Docker, and pytest.

## Features

- `/start` and `/help` commands
- Telegram user registration with admin flagging
- Conversation memory persisted in SQLAlchemy models
- Multi-provider AI interface with OpenRouter implementation
- Streaming chat completions and Telegram Markdown replies
- Admin `/stats` command
- Voice, PDF, text document, and image-generation extension points
- In-memory rate limiting middleware
- SQLite development database and PostgreSQL-ready async SQLAlchemy URL support
- Alembic migrations
- Docker and Railway configuration

## OpenRouter models

The app enforces free OpenRouter models by requiring `OPENROUTER_MODEL` to end in `:free`. The default is:

```env
OPENROUTER_MODEL=meta-llama/llama-3.1-8b-instruct:free
```

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
cp .env.example .env
alembic upgrade head
python -m app.bot.main
```

For SQLite, the bot also creates tables on startup to simplify local development.

## Railway deployment

1. Create a Railway project from this repository.
2. Add environment variables from `.env.example`.
3. Use the included `Dockerfile` and `railway.json`.
4. For PostgreSQL, set a URL like `postgresql+asyncpg://USER:PASSWORD@HOST:PORT/DB`.
5. Run `alembic upgrade head` as a release command or one-off Railway job before starting the bot.

## Project structure

```text
app/ai              AI provider abstractions and OpenRouter implementation
app/bot             aiogram application entrypoint
app/config          environment-driven settings
app/database        async SQLAlchemy session setup
app/handlers        Telegram command and message handlers
app/middlewares     database and rate-limit middlewares
app/models          SQLAlchemy ORM models
app/repositories    data access layer
app/services        business services
app/memory          conversation memory orchestration
app/utils           logging and shared utilities
```

## Testing

```bash
pytest
ruff check .
```
