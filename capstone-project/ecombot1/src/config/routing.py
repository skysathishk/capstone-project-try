from src.config.settings import (
    OPENROUTER_FALLBACK_MODEL,
    OPENROUTER_MODEL_DEEP,
    OPENROUTER_MODEL_FAST,
)


def route_model_for_prompt(prompt: str) -> dict[str, str]:
    return {
        "selected_model": OPENROUTER_MODEL_FAST,
        "fallback_model": OPENROUTER_FALLBACK_MODEL,
        "route": "fast",
    }


def fallback_for_error(primary_model: str, error_type: str) -> dict[str, str]:
    return {
        "primary_model": primary_model,
        "fallback_model": OPENROUTER_FALLBACK_MODEL,
        "reason": error_type,
        "action": "switched_to_fallback",
    }