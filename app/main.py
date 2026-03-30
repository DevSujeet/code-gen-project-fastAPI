from fastapi import FastAPI
from app.api.v1.generate import router as generate_router
from app.core.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="FastAPI backend for the hybrid VS Code + Python code generator.",
)
app.include_router(generate_router, prefix="/api/v1", tags=["generate"])


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "env": settings.app_env}
