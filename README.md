# Agentic Order Automation

Bootstrap iniziale di un backend Django API-first per gestione ordini con workflow LangGraph stub, admin Django e task Celery per automazioni simulate.

## Stack

- Backend: Django, Django REST Framework, Celery, Redis
- Workflow: LangChain, LangGraph
- Storage: PostgreSQL
- Automazione: script Python mock per sistemi esterni
- Python: `uv`

## Quickstart

```bash
cp .env.example .env
cd backend
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

## API stub iniziali

- `GET /api/v1/health/`
- `POST /api/v1/orders/`
- `POST /api/v1/orders/{id}/evaluate/`

## Note

Questo repository contiene soltanto la struttura minima di bootstrap; decision engine, connettori esterni e politiche operative verranno implementati separatamente.
