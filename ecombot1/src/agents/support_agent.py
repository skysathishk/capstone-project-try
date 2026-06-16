import logging
import os

import litellm
from dotenv import load_dotenv
from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm

from src.rag.retriever import search_knowledge_base
from src.tools.order_tools import cancel_order, get_invoice, get_order_status
from src.tools.product_tools import (
    check_stock,
    get_session_summary,
    lookup_product,
    save_customer_name,
)

load_dotenv()

logging.getLogger("asyncio").setLevel(logging.CRITICAL)
os.environ.setdefault("LITELLM_LOG", "ERROR")
for _name in ("LiteLLM", "LiteLLM Router", "LiteLLM Proxy"):
    _log = logging.getLogger(_name)
    _log.setLevel(logging.CRITICAL)
    _log.propagate = False
litellm.suppress_debug_info = True

_MODEL = os.getenv("OPENROUTER_MODEL_FAST", os.getenv("OPENROUTER_MODEL", "openrouter/google/gemini-2.5-flash"))

_INSTRUCTION = """
You are eComBot, a customer support assistant for an electronics e-commerce store.

You can help with:
- Order status, cancellation, and invoice support
- Product discovery and stock checks
- FAQ and policy answers from the knowledge base

Rules:
- Be concise, polite, and practical.
- Always use tools for order and product facts.
- Use search_knowledge_base for policy and warranty questions.
- Do not invent order, stock, or warranty details.
- Ask for order ID when required.
- Save customer name when they introduce themselves.
- Use session memory across turns for last order/product context.
- If information is missing, ask one clear follow-up question.
- If asked outside e-commerce support/sales, politely decline and redirect.
""".strip()

support_agent = LlmAgent(
    name="support_agent",
    model=LiteLlm(model=_MODEL),
    instruction=_INSTRUCTION,
    description="Support agent with tools, memory, retrieval, and MCP wrappers.",
    tools=[
        get_order_status,
        cancel_order,
        get_invoice,
        lookup_product,
        check_stock,
        save_customer_name,
        get_session_summary,
        search_knowledge_base,
    ],
)

# ADK Web convention: expose a root_agent symbol.
root_agent = support_agent
