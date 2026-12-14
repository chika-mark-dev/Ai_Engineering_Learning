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
| 1 | Prompt Notebook | Django + DRF API, React frontend, Postgres, saving and versioning prompts | Planned |
| 2 | Metered LLM Gateway | Usage limits, per-user billing, Redis, Celery background jobs | Planned |
| 3 | Cited Docs RAG | Embeddings, pgvector, retrieval, answers with citations | Planned |
| 4 | KnowledgeDesk | Multi-tenant RAG product that combines everything above | Planned |

## Project 0: CLI chatbot

A terminal chatbot using the OpenAI-compatible SDK with Groq.

- Streams replies as they are generated
- Tracks the cost of each conversation
- Counts tokens with `tiktoken` and enforces limits
- Keeps a sliding window of history so long chats don't overflow the context

## Dev environment

Everything runs on Ubuntu (WSL on Windows). My laptop has Intel graphics only, so there is no CUDA. PyTorch is the CPU build, which is enough for learning and for projects that call hosted models through an API. Heavy training goes to Google Colab or Kaggle.

| Tool | Version | What I use it for |
|------|---------|-------------------|
| Python + [uv](https://docs.astral.sh/uv/) | 3.12 | Main language, packages, virtual environments |
| PyTorch (CPU) | 2.15 | Neural networks and model experiments |
| numpy, matplotlib, Jupyter | latest | Number crunching, charts, notebooks |
| Node 22 + pnpm (via fnm) | 22 | TypeScript tools and agents |
| Rust + cargo | 1.100 | Performance-critical code |
| Julia | 1.13 | Maths foundations |
| Git + GitHub | n/a | Version control and this public log |

## Getting started

```bash
git clone https://github.com/chika-mark-dev/Ai_Engineering_Learning.git
cd Ai_Engineering_Learning

uv venv
source .venv/bin/activate
uv pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
uv pip install numpy matplotlib jupyter
```

Check the whole setup with one command:

```bash
python verify.py
```

It reports the Python version, whether numpy, matplotlib and torch import, whether CUDA is available (`False` is expected on my machine), and whether node, pnpm, rustc, cargo, julia and git are installed.

If a tool shows as missing right after installing it, the terminal usually just needs its PATH reloaded (`source ~/.bashrc`).

## Repo structure

```text
Ai_Engineering_Learning/
├── verify.py        # environment checker
├── hello/           # hello world in Python, Rust, Julia and TypeScript
├── .gitignore
└── README.md
```

Project folders get added here as I build them.

## Tech stack for the projects

- Python 3.12, managed with uv
- Django + Django REST Framework
- PostgreSQL with pgvector
- Redis and Celery
- Docker
- Any LLM provider with an OpenAI-compatible API

## Secrets

API keys go in a `.env` file, which is listed in `.gitignore`. This repo is public, so `.env` is never committed.

## How I work

- Build first, then write down what broke and why.
- Small commits with clear messages.
- Each project ends with a short "what I'd do differently" note.

## Author

**Chika** | Backend engineer | [GitHub](https://github.com/chika-mark-dev)
