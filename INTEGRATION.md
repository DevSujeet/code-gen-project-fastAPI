# Integration Guide

## Startup order

1. Start the FastAPI backend
2. Start the VS Code extension in Extension Development Host
3. Open the extension command
4. Generate project
5. Write files into the chosen workspace

## Local development example

### Backend

```bash
cd python-fastapi-backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

### Extension

```bash
cd vscode-extension
npm install
npm run compile
```

Then in VS Code use `Fn + F5` and run `Project Generator: Open`.
