# Alert Triage Agent (in progress)
A Django + DRF + Celery service that triages security alerts with an LLM agent (tool calling).

**Stack:** Python, Django, DRF, Celery, Redis, Docker, Ollama (Qwen 2.5) via OpenAI-compatible API

**Done:** Alert model, serializer with read-only agent fields, request-timing middleware
**Next:** REST API (ViewSet), Celery task + LLM agent loop with tools, tests, docker-compose
