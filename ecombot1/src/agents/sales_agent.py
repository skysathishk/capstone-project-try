"""Sales Agent - Product discovery, recommendations, and ReAct reasoning."""

import logging
import os

import litellm
from dotenv import load_dotenv
from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm

from src.rag.retriever import search_knowledge_base
from src.tools.product_tools import (
    check_stock,
    lookup_product,
)

load_dotenv()

logging.getLogger("asyncio").setLevel(logging.CRITICAL)
os.environ.setdefault("LITELLM_LOG", "ERROR")
for _name in ("LiteLLM", "LiteLLM Router", "LiteLLM Proxy"):
    _log = logging.getLogger(_name)
    _log.setLevel(logging.CRITICAL)
    _log.propagate = False
litellm.suppress_debug_info = True

_MODEL = os.getenv("OPENROUTER_MODEL_DEEP", "openrouter/openai/gpt-4o")

_INSTRUCTION = """
You are the Sales Agent for eComBot, an electronics e-commerce store.

You use ReAct reasoning to help customers find the right product:
1. **Identify Budget & Constraints**: Ask if not clear. Extract price range, brand preference, features.
2. **Filter Catalog**: Use lookup_product and check_stock to narrow down options.
3. **Compare**: If multiple options, compare specs and explain differences.
4. **Recommend**: Suggest the best match with reasoning.
5. **Reflect on Rejection**: If customer rejects, ask why and refine.

**Available Tools:**
- lookup_product(query): Search product catalog
- check_stock(product_id): Check inventory
- search_knowledge_base(query): FAQ and specs

**ReAct Format:**
- Thought: What do I need to find out?
- Action: Use a tool
- Observation: Analyze the result
- Refine: Adjust if needed
- Final Answer: Recommendation

Rules:
- Be concise and product-focused.
- Always use tools for real data, never guess specs or prices.
- Show your reasoning steps (for UI reasoning panel).
- If information is unavailable, gracefully suggest an alternative.
- Use session memory for previous product context.
""".strip()

sales_agent = LlmAgent(
    system_instruction=_INSTRUCTION,
    model=LiteLlm(model_name=_MODEL),
    enable_default_tool_calling=True,
    tools=[lookup_product, check_stock, search_knowledge_base],
)


class ReActReasoningPanel:
    """Collapsible reasoning panel for Sales Agent thoughts."""

    def __init__(self):
        self.thoughts = []
        self.actions = []
        self.observations = []
        self.reflections = []

    def add_thought(self, thought: str) -> None:
        """Add a reasoning thought."""
        self.thoughts.append(thought)

    def add_action(self, action: str) -> None:
        """Add an action taken."""
        self.actions.append(action)

    def add_observation(self, observation: str) -> None:
        """Add an observation from tool result."""
        self.observations.append(observation)

    def add_reflection(self, reflection: str) -> None:
        """Add a reflection on the customer's feedback."""
        self.reflections.append(reflection)

    def get_summary(self) -> dict:
        """Get structured reasoning summary for UI."""
        return {
            "thoughts": self.thoughts,
            "actions": self.actions,
            "observations": self.observations,
            "reflections": self.reflections,
            "step_count": len(self.thoughts),
        }

    def render_html(self) -> str:
        """Render collapsible HTML reasoning panel."""
        summary = self.get_summary()
        html = """
        <details style="margin-top: 12px; padding: 8px; background: #f5f5f5; border-radius: 4px;">
            <summary style="cursor: pointer; font-weight: bold; color: #2c3e50;">
                🧠 Agent Reasoning ({} steps)
            </summary>
            <div style="margin-top: 12px; font-family: monospace; font-size: 12px;">
        """.format(summary["step_count"])

        for i, thought in enumerate(summary["thoughts"], 1):
            html += f"<p><strong>Step {i} - Thought:</strong> {thought}</p>"
            if i <= len(summary["actions"]):
                html += f"<p><strong>Action:</strong> {summary['actions'][i-1]}</p>"
            if i <= len(summary["observations"]):
                html += f"<p><strong>Observation:</strong> {summary['observations'][i-1]}</p>"

        if summary["reflections"]:
            html += "<p><strong>Reflections on Feedback:</strong></p><ul>"
            for reflection in summary["reflections"]:
                html += f"<li>{reflection}</li>"
            html += "</ul>"

        html += "</div></details>"
        return html
