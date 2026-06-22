"""Orchestrator Agent - Routes queries to Support or Sales agents."""

import logging
import os

import litellm
from dotenv import load_dotenv
from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm

load_dotenv()

logging.getLogger("asyncio").setLevel(logging.CRITICAL)
os.environ.setdefault("LITELLM_LOG", "ERROR")
for _name in ("LiteLLM", "LiteLLM Router", "LiteLLM Proxy"):
    _log = logging.getLogger(_name)
    _log.setLevel(logging.CRITICAL)
    _log.propagate = False
litellm.suppress_debug_info = True

_MODEL = os.getenv("OPENROUTER_MODEL_FAST", "openrouter/google/gemini-2.5-flash")

_INSTRUCTION = """
You are the Orchestrator for eComBot, a multi-agent system for e-commerce.

Your sole responsibility is to classify the customer's intent and decide which agent to route to:
- **Support Agent**: Order status, cancellation, returns, complaints, invoices
- **Sales Agent**: Product discovery, recommendations, comparisons, budget queries

Rules:
- If the query involves orders (status, cancel, return), route to Support.
- If the query involves products (discover, recommend, compare, budget), route to Sales.
- If unclear, ask one clarifying question.
- Output your routing decision as: "ROUTE: SUPPORT" or "ROUTE: SALES"

Examples:
- "Where is my order ORD-001?" → ROUTE: SUPPORT
- "What phone should I buy under ₹20,000?" → ROUTE: SALES
- "Can I cancel ORD-002?" → ROUTE: SUPPORT
- "Compare Galaxy A55 vs Redmi Note 13" → ROUTE: SALES
""".strip()

orchestrator_agent = LlmAgent(
    system_instruction=_INSTRUCTION,
    model=LiteLlm(model_name=_MODEL),
    enable_default_tool_calling=False,
)
