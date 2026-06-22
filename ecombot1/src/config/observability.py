"""LangSmith observability and cost tracking."""

import os
from datetime import datetime
from typing import Any, Optional

from langsmith import Client

# Initialize LangSmith client if API key is available
LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")
LANGSMITH_PROJECT = os.getenv("LANGSMITH_PROJECT", "ecombot1")
LANGSMITH_ENABLED = bool(LANGSMITH_API_KEY)

if LANGSMITH_ENABLED:
    client = Client(api_key=LANGSMITH_API_KEY)
else:
    client = None


class CostTracker:
    """Track token usage and cost per session."""

    def __init__(self, session_id: str):
        self.session_id = session_id
        self.start_time = datetime.utcnow()
        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self.total_cost = 0.0
        self.calls = []

    def record_call(
        self,
        agent_name: str,
        model: str,
        input_tokens: int,
        output_tokens: int,
        cost: float,
        latency_ms: float,
    ) -> None:
        """Record a single model call."""
        self.total_input_tokens += input_tokens
        self.total_output_tokens += output_tokens
        self.total_cost += cost
        self.calls.append(
            {
                "agent": agent_name,
                "model": model,
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "cost": cost,
                "latency_ms": latency_ms,
                "timestamp": datetime.utcnow().isoformat(),
            }
        )

    def get_summary(self) -> dict[str, Any]:
        """Get session cost summary."""
        duration_s = (datetime.utcnow() - self.start_time).total_seconds()
        return {
            "session_id": self.session_id,
            "duration_seconds": duration_s,
            "total_input_tokens": self.total_input_tokens,
            "total_output_tokens": self.total_output_tokens,
            "total_cost_usd": round(self.total_cost, 4),
            "num_calls": len(self.calls),
            "calls": self.calls,
        }


def configure_langsmith(project_name: Optional[str] = None) -> None:
    """Configure LangSmith tracing environment variables."""
    if not LANGSMITH_ENABLED:
        return

    project = project_name or LANGSMITH_PROJECT
    os.environ["LANGCHAIN_TRACING_V2"] = "true"
    os.environ["LANGCHAIN_PROJECT"] = project
    os.environ["LANGCHAIN_API_KEY"] = LANGSMITH_API_KEY


def log_to_langsmith(
    session_id: str,
    user_id: str,
    event_type: str,
    data: dict[str, Any],
) -> None:
    """Log structured event to LangSmith."""
    if not LANGSMITH_ENABLED or not client:
        return

    try:
        client.log_feedback(
            run_id=session_id,
            key=event_type,
            score=1.0,
            comment=str(data),
        )
    except Exception as e:
        print(f"[LangSmith] Log failed: {e}")
