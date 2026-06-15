from src.config.settings import (
    OPENROUTER_FALLBACK_MODEL,
    OPENROUTER_MODEL_DEEP,
    OPENROUTER_MODEL_FAST,
)

_DEEP_SIGNALS = {
    "compare",
    "complaint",
    "refund",
    "escalate",
    "cancel",
    "recommend",
    "under",
    "budget",
}


def route_model_for_prompt(prompt: str) -> dict[str, str]:
    lower = prompt.lower()
    selected = OPENROUTER_MODEL_DEEP if any(s in lower for s in _DEEP_SIGNALS) else OPENROUTER_MODEL_FAST
    return {
        "selected_model": selected,
        "fallback_model": OPENROUTER_FALLBACK_MODEL,
        "route": "deep" if selected == OPENROUTER_MODEL_DEEP else "fast",
    }


def fallback_for_error(primary_model: str, error_type: str) -> dict[str, str]:
    return {
        "primary_model": primary_model,
        "fallback_model": OPENROUTER_FALLBACK_MODEL,
        "reason": error_type,
        "action": "switched_to_fallback",
    }
