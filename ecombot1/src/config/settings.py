import os

APP_NAME = "ecombot1"
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openrouter/google/gemini-2.5-flash")
OPENROUTER_MODEL_FAST = os.getenv("OPENROUTER_MODEL_FAST", "openrouter/google/gemini-2.5-flash")
OPENROUTER_MODEL_DEEP = os.getenv("OPENROUTER_MODEL_DEEP", "openrouter/openai/gpt-4o")
OPENROUTER_FALLBACK_MODEL = os.getenv(
	"OPENROUTER_FALLBACK_MODEL", "openrouter/openai/gpt-4o-mini"
)

MCP_SIMULATE_FAILURE = os.getenv("MCP_SIMULATE_FAILURE", "none")

# LangSmith Configuration
LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY", "")
LANGSMITH_PROJECT = os.getenv("LANGSMITH_PROJECT", "ecombot1")
LANGSMITH_ENABLED = bool(LANGSMITH_API_KEY)

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
PRODUCTS_JSON = os.path.join(BASE_DIR, "rag", "data", "products.json")
FAQ_JSON = os.path.join(BASE_DIR, "rag", "data", "faq.json")
