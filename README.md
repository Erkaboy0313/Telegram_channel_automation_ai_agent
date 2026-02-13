# AI Programming Telegram Bot

A Telegram bot that:

- 💬 Answers **programming-related questions only**
- 🧠 Keeps per-user chat memory using Redis
- 📰 Automatically generates and posts content to a Telegram channel
- 🔄 Supports multiple AI providers (Ollama or OpenAI) via `.env` configuration

---

## Features

- Short, clear, solution-focused answers
- Isolated memory per user
- Automatic scheduled posts
- Single async event loop
- Switch AI provider without code changes

---

## Requirements

- Python 3.10+
- Redis server running locally
- Telegram Bot Token
- One AI provider:
  - Ollama (local)
  - OR OpenAI API key

---

## Installation

### 1. Install dependencies

```bash
pip install aiogram redis httpx python-dotenv apscheduler

```

### 2. Run Redis

```
redis-server on docker or windows
```
### 3. Configuration

## Option A — Ollama (Local)

LLM_PROVIDER=ollama
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama3:8b

TELEGRAM_TOKEN=your_bot_token
CHANNEL_ID=@your_channel
REDIS_URL=redis://localhost:6379

-- Make sure Ollama is running.

## Option B — OpenAI

LLM_PROVIDER=openai
OPENAI_API_KEY=sk-xxxx
OPENAI_MODEL=gpt-4o-mini

TELEGRAM_TOKEN=your_bot_token
CHANNEL_ID=@your_channel
REDIS_URL=redis://localhost:6379

### run
```
python main.py
```

### How It Works

Telegram messages → ChatService
ChatService → Redis (per-user memory)
ChatService → LLM (Ollama or OpenAI)
Scheduler → Generates automatic channel posts
All services run in one async event loop


### ATTENTION service is not fully tested, there might be bugs.