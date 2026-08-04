# Alex v2 Telegram AI Assistant

Alex v2 is a production-ready Telegram AI assistant built with Python 3.12, aiogram 3, SQLAlchemy 2, Alembic, and OpenRouter free models.

## Features

- `/start` and `/help` commands
- User registration and persisted conversation memory
- Provider-based AI abstraction with OpenRouter implementation
- Streaming response edits in Telegram with Markdown
- Admin `/stats` command
- Voice transcription and image generation extension points
- PDF, DOCX, and text document extraction
- In-memory rate limiting middleware
- JSON logging via structlog
- SQLite development database and PostgreSQL-ready async SQLAlchemy URL support
- Docker and Railway deployment files
- pytest test suite

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
cp .env.example .env
alembic upgrade head
python -m app.bot.main
```

## Environment

Use free OpenRouter models only. The default model is `mistralai/mistral-7b-instruct:free`; any configured model must end with `:free`.

## Deployment on Railway

1. Create a Railway project from this repository.
2. Add the variables from `.env.example`.
3. For PostgreSQL, set `DATABASE_URL` to an async SQLAlchemy URL such as `postgresql+asyncpg://user:pass@host:5432/db`.
4. Railway uses `railway.json` to run migrations and start polling.

## Tests

```bash
pytest
```
