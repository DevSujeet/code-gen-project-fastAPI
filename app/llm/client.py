from app.core.config import get_settings


def get_llm_provider_name() -> str:
    return get_settings().llm_provider
