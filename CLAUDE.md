# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Commands

### Using uv (Preferred)

```bash
# Install/sync all dependencies (including dev)
uv sync --all-extras

# Or sync specific groups
uv sync --extra dev --extra test

# Run your application
uv run python -m uvicorn app.main:app --app-dir ./src

# Run tests
uv run pytest

# Run formatting/linting
uv run black .
uv run pylint src/
uv run pyright src/

# Add new dependencies as needed
uv add requests
uv add --dev jupyter

# Update dependencies
uv lock --upgrade
```

### Make Commands (Alternative)

```bash
# Install dependencies (requires uv: https://docs.astral.sh/uv/getting-started/installation/)
make init

# Run locally (without Docker)
make run

# Run with Docker Compose (includes Ollama)
make run_local

# Run tests
make test

# Run with coverage
make coverage-test

# Run integration tests
make integration-test

# Clean up containers
make tear_down_containers
```

## Architecture Overview

This is a FastAPI application using LangGraph for workflow orchestration with a clean architecture pattern:

- **FastAPI** serves as the web framework with Prometheus monitoring
- **LangGraph Functional API** handles workflow orchestration using the `@entrypoint` and `@task` decorators
- **Multi-LLM Support** via `model_config.py` - supports Ollama (local dev) and Gemini (production)
- **Clean Architecture** with domain models separated from API payloads
- **uv** for fast Python package management and dependency resolution

### Key Architecture Components

1. **API Layer** (`src/app/api/`):
   - `/v1/` contains versioned API endpoints
   - `payloads/dto.py` - API request/response payloads
   - `routers/agents.py` - HTTP endpoints that call LangGraph workflows

2. **Domain Layer** (`src/app/internal/domain/`):
   - `models.py` - Core domain models used by workflows

3. **Workflow Layer** (`src/app/internal/workflows/`):
   - Each workflow has its own directory
   - `entrypoint.py` - Main workflow using `@entrypoint` decorator
   - `tasks/` - Individual tasks using `@task` decorator

4. **Configuration** (`src/app/internal/config/`):
   - `model_config.py` - Centralized LLM configuration with provider switching

### LangGraph Patterns

- Use `@entrypoint(checkpointer=checkpointer)` for main workflows
- Use `@task` decorator for individual processing steps
- Workflows receive domain models and return domain models (API uses payloads for serialization)
- Memory persistence handled via `MemorySaver` checkpointer

### Model Configuration

Switch between LLM providers via environment variables:

- `MODEL_PROVIDER=ollama` or `MODEL_PROVIDER=gemini`
- Ollama models: `llama3.2:1b`, `phi3:mini`, `llama3.2:3b`
- Gemini models: `gemini-1.5-flash`, `gemini-1.5-pro`

### Adding New Workflows

1. Create directory: `src/app/internal/workflows/your_workflow/`
2. Add `entrypoint.py` with `@entrypoint` decorated function
3. Add tasks in `tasks/` directory with `@task` decorators
4. Add domain models to `src/app/internal/domain/models.py`
5. Add API payloads to `src/app/api/v1/payloads/dto.py`
6. Add router endpoint in `src/app/api/v1/routers/agents.py`

### Testing

- Unit tests in `test/`
- Integration tests use Docker Compose setup
- Use `pytest -m integration` for integration tests only
- Coverage target: 70%

