# AI Engineering Learning

My public learning log for becoming an AI engineer. I learn by building, so every topic here ends in working code, not just notes.

## What this repo is

- A place where I build AI projects from scratch and document what I learn.
- Python scripts first, then full Django backends once the basics are solid.
- Each project has its own folder, its own README, and its own list of lessons learned.

## Roadmap

| # | Project | What I'm learning | Status |
|---|---------|-------------------|--------|
| 0 | CLI chatbot | LLM API calls, streaming, token counting, cost tracking, chat history limits | Done |
| 1 | Prompt Notebook | Django + DRF API, Postgres, saving and versioning prompts | Planned |
| 2 | Metered LLM Gateway | Usage limits, per-user billing, Redis, Celery background jobs | Planned |
| 3 | Cited Docs RAG | Embeddings, pgvector, retrieval, answers with citations | Planned |
| 4 | KnowledgeDesk | Multi-tenant RAG product that combines everything above | Planned |

## Project 0: CLI chatbot

A terminal chatbot using the OpenAI-compatible SDK with Groq.

- Streams replies as they are generated
- Tracks the cost of each conversation
- Counts tokens with `tiktoken` and enforces limits
- Keeps a sliding window of history so long chats don't overflow the context

## Tech stack

- Python 3.12, managed with [uv](https://docs.astral.sh/uv/)
- Django + Django REST Framework
- PostgreSQL with pgvector
- Redis and Celery
- Docker
- Any LLM provider with an OpenAI-compatible API

## Getting started

```bash
git clone https://github.com/chika-mark-dev/Ai_Engineering_Learning.git
cd Ai_Engineering_Learning

uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
```

Each project folder has its own setup steps. Read its README first.

### API keys

Copy `.env.example` to `.env` and add your own key:

```bash
cp .env.example .env
```

Never commit `.env`. It is listed in `.gitignore`.

## Repo structure

```text
Ai_Engineering_Learning/
├── 00-cli-chatbot/
├── 01-prompt-notebook/
├── 02-llm-gateway/
├── 03-cited-docs-rag/
├── 04-knowledgedesk/
└── notes/
```

## How I work

- Build first, then write down what broke and why.
- Small commits with clear messages.
- Each project ends with a short "what I'd do differently" note.

## Author

**Chika** | Backend engineer | [GitHub](https://github.com/chika-mark-dev)
