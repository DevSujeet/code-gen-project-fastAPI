from app.core.config import get_settings


def provider_summary() -> dict[str, str]:
    settings = get_settings()
    return {
        "provider": settings.llm_provider,
        "openai_model": settings.openai_model,
        "openai_base_url": settings.openai_base_url,
    }
