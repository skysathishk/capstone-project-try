from src.config.routing import fallback_for_error, route_model_for_prompt
from src.rag.retriever import search_knowledge_base


def test_route_simple_prompt_to_fast() -> None:
    route = route_model_for_prompt("Do you have chargers?")
    assert route["route"] == "fast"


def test_route_complex_prompt_to_deep() -> None:
    route = route_model_for_prompt("Please compare and recommend phones under 20000")
    assert route["route"] == "deep"


def test_fallback_payload() -> None:
    info = fallback_for_error("openrouter/google/gemini-2.5-flash", "timeout")
    assert info["action"] == "switched_to_fallback"


def test_rag_grounded_hit() -> None:
    result = search_knowledge_base("What is your return policy?")
    assert result["grounded"] is True
    assert len(result["sources"]) >= 1


def test_rag_unknown_query() -> None:
    result = search_knowledge_base("What is the cooling system in product ZX-999?")
    assert result["grounded"] is False
