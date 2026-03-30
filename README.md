# AI Project Generator Python FastAPI Backend

This is the backend service for the hybrid code generator system.

## What this project does

The backend:
- receives a structured generation request from the VS Code extension
- validates project inputs, models, and relations
- builds an internal `ProjectSpec`
- creates a project plan
- generates a starter project bundle
- validates the generated files
- returns a structured JSON response

For the initial version, generation is deterministic and template-driven.

## Project structure

```text
python-fastapi-backend/
├── app/
│   ├── api/
│   │   └── v1/
│   │       └── generate.py
│   ├── core/
│   │   └── config.py
│   ├── llm/
│   │   ├── client.py
│   │   └── providers.py
│   ├── schemas/
│   │   ├── plan.py
│   │   ├── request.py
│   │   ├── response.py
│   │   └── spec.py
│   ├── services/
│   │   ├── generator_service.py
│   │   ├── orchestration_service.py
│   │   ├── planner_service.py
│   │   ├── prompt_builder.py
│   │   ├── spec_builder.py
│   │   └── validator_service.py
│   └── main.py
├── .env.example
├── requirements.txt
└── README.md
```

## Module guide

### `app/main.py`
Creates the FastAPI app, loads settings, registers routes, and exposes `/health`.

### `app/core/config.py`
Loads environment-based settings using `pydantic-settings`.

### `app/api/v1/generate.py`
Exposes `POST /api/v1/generate-project`.

### `app/schemas/request.py`
Defines the request contract, including models and relations, and validates references.

### `app/schemas/spec.py`
Defines the normalized internal project spec used by the backend.

### `app/schemas/plan.py`
Defines the planner output structure.

### `app/schemas/response.py`
Defines the generated project bundle returned to the extension.

### `app/services/spec_builder.py`
Normalizes request data into `ProjectSpec`.

### `app/services/prompt_builder.py`
Contains future-facing planner, generator, and validator prompt helpers.

### `app/services/planner_service.py`
Decides which folders and files should exist based on features, models, and relations.

### `app/services/generator_service.py`
Builds starter file contents for FastAPI, config, models, schemas, routes, services, and Docker/test files.

### `app/services/validator_service.py`
Rejects unsafe and duplicate file paths.

### `app/services/orchestration_service.py`
Runs spec building, planning, generation, and validation in sequence.

### `app/llm/*`
Provider placeholders for later LLM integration.

## How to run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Backend default URL:

```text
http://127.0.0.1:8000
```

## Integration with the VS Code extension

The extension calls:

```text
POST /api/v1/generate-project
```

The backend returns:
- `project_name`
- `folders`
- `files`
- `notes`

Keep that contract stable and the extension will continue to work.
