from __future__ import annotations

import json
import re
from typing import Any

from src.config.settings import FAQ_JSON, PRODUCTS_JSON


def _tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def _load_docs() -> list[dict[str, Any]]:
    docs: list[dict[str, Any]] = []

    with open(PRODUCTS_JSON, "r", encoding="utf-8") as f:
        products = json.load(f)
    for p in products:
        content = f"{p.get('name', '')} {p.get('description', '')} {p.get('category', '')}"
        docs.append({"source": "products", "id": p.get("product_id", ""), "content": content, "raw": p})

    with open(FAQ_JSON, "r", encoding="utf-8") as f:
        faqs = json.load(f)
    for idx, q in enumerate(faqs, start=1):
        content = f"{q.get('question', '')} {q.get('answer', '')}"
        docs.append({"source": "faq", "id": q.get("id", f"faq-{idx}"), "content": content, "raw": q})

    return docs


def retrieve_context(query: str, top_k: int = 3) -> list[dict[str, Any]]:
    q_tokens = _tokens(query)
    if not q_tokens:
        return []

    scored = []
    for d in _load_docs():
        overlap = len(q_tokens.intersection(_tokens(d["content"])))
        if overlap >= 2:
            scored.append((overlap, d))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [item[1] for item in scored[:top_k]]


def search_knowledge_base(query: str) -> dict[str, Any]:
    """Retrieve supporting docs for a user question from the local knowledge base."""
    matches = retrieve_context(query)
    if not matches:
        return {
            "grounded": False,
            "answer": "I could not verify that from the knowledge base yet.",
            "sources": [],
        }

    sources = [{"source": m["source"], "id": m["id"]} for m in matches]
    snippets = [m["content"][:180] for m in matches]
    return {
        "grounded": True,
        "answer": "I found relevant support information in the knowledge base.",
        "sources": sources,
        "snippets": snippets,
    }