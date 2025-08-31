# {{.ApplicationName}}

This repository contains a simple Python application that includes a health check controller. The health check controller
provides a basic endpoint to determine the health status of the application.

## Features

- **FastAPI** - Modern, fast web framework for building APIs
- **LangGraph Functional API** - Workflow orchestration with functional programming paradigms
- **Multi-LLM Support** - Configurable providers (Ollama for local dev, Gemini for production)
- **Docker Compose** - Complete local development environment
- **Template Structure** - Easily extensible for custom workflows
- **Monitoring** - Built-in Prometheus metrics and health checks
- **Testing** - Comprehensive test suite with pytest

## Quick Start

### Prerequisites

- Python 3.13+
- Docker & Docker Compose
- [uv](https://docs.astral.sh/uv/getting-started/installation/) (for fast dependency management)

### 1. Clone and Setup

```bash
git clone https://github.com/{{.GitHubAccount}}/{{.ApplicationName}}.git
cd {{.ApplicationName}}
cp .env.example .env
```

### 2. Local Development with Ollama

```bash
# Start all services (API + Ollama)
make run_local

# This will:
# - Build the Docker containers
# - Start API server on port 8080
# - Start Ollama on port 11434
# - Pull required models (llama3.2:1b, phi3:mini)
```

### 3. Test the API

```bash
# Check health
curl http://localhost:8080/healthz

# Process documents
curl -X POST "http://localhost:8080/v1/process-documents" \
  -H "Content-Type: application/json" \
  -d '{
    "thread_id": "test-123",
    "document_paths": ["/assets/sample.pdf"],
    "processing_config": {
      "extract_text": true,
      "extract_structured": true
    }
  }'
```

## Configuration

### Environment Variables

```bash
# Model Configuration
MODEL_PROVIDER=ollama                    # 'ollama' or 'gemini'
OLLAMA_BASE_URL=http://ollama:11434     # Ollama service URL
OLLAMA_MODEL=llama3.2:1b                # Ollama model name
GEMINI_MODEL=gemini-1.5-flash           # Gemini model name
GOOGLE_API_KEY=your-api-key             # Required for Gemini

# Application Settings
LOG_LEVEL=INFO
```

### Switching Between Providers

**Local Development (Ollama):**

```bash
MODEL_PROVIDER=ollama
OLLAMA_MODEL=llama3.2:1b
```

**Production (Gemini):**

```bash
MODEL_PROVIDER=gemini
GEMINI_MODEL=gemini-1.5-flash
GOOGLE_API_KEY=your-actual-api-key
```

## Architecture

```
src/
├── app/
│   ├── api/v1/
│   │   ├── models/workflows.py       # Pydantic models
│   │   ├── routers/agents.py         # API endpoints
│   │   └── v1.py                     # Router configuration
│   ├── internal/
│   │   ├── config/model_config.py    # LLM configuration
│   │   ├── logger/logger.py          # Logging setup
│   │   └── workflows/                # LangGraph workflows
│   │       └── document_processing/
│   │           ├── entrypoint.py     # Main workflow
│   │           └── tasks/            # Individual tasks
│   └── main.py                       # FastAPI application
```

## Customizing the Template

### 1. Adding New Workflows

Create a new workflow directory:

```bash
mkdir -p src/app/internal/workflows/your_workflow
```

Implement your workflow:

```python
# src/app/internal/workflows/your_workflow/entrypoint.py
from langgraph.func import entrypoint
from app.internal.config.model_config import model_config

@entrypoint
async def your_workflow(request: YourRequest) -> YourResponse:
    model = model_config.get_chat_model()
    # Your workflow logic here
    return response
```

### 2. Creating Custom Models

```python
# src/app/api/v1/models/your_models.py
from pydantic import BaseModel, Field

class YourRequest(BaseModel):
    input_data: str = Field(description="Your input description")

class YourResponse(BaseModel):
    output_data: str = Field(description="Your output description")
```

### 3. Adding New Tasks

```python
# src/app/internal/workflows/your_workflow/tasks/your_task.py
from langgraph.func import task
from app.internal.config.model_config import model_config

@task
async def your_task(input_data: str) -> str:
    model = model_config.get_chat_model()
    # Task implementation
    return result
```

## Available Models

### Ollama Models (Local Development)

- `llama3.2:1b` - Fast, lightweight model
- `phi3:mini` - Microsoft's efficient model
- `llama3.2:3b` - Larger model for better quality

### Gemini Models (Production)

- `gemini-1.5-flash` - Fast, cost-effective
- `gemini-1.5-pro` - Higher quality, slower

## Development Workflow

### Using uv (Recommended)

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
uv run ruff check .
uv run mypy src/

# Add new dependencies as needed
uv add requests
uv add --dev jupyter

# Update dependencies
uv lock --upgrade
```

### Make Commands

```bash
# Install dependencies
make init

# Run locally (without Docker)
make run

# Run tests
make test

# Run with coverage
make coverage-test

# Run integration tests
make integration-test

# Clean up containers
make tear_down_containers
```

## API Endpoints

### Health Checks

- `GET /healthz` - Health check
- `GET /readyz` - Readiness check
- `GET /metrics` - Prometheus metrics

### Workflows

- `POST /v1/process-documents` - Document processing workflow

## Monitoring

The template includes built-in monitoring:

- **Prometheus Metrics**: Available at `/metrics`
- **Health Checks**: `/healthz` and `/readyz`
- **Structured Logging**: JSON logs with request tracing
