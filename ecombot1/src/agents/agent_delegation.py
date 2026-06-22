"""Multi-Agent Delegation and Routing."""

from enum import Enum
from typing import Any, Optional

from src.agents.orchestrator_agent import orchestrator_agent
from src.agents.sales_agent import sales_agent
from src.agents.support_agent import support_agent


class AgentType(Enum):
    """Agent types in the multi-agent system."""
    ORCHESTRATOR = "orchestrator"
    SUPPORT = "support"
    SALES = "sales"


class AgentRouter:
    """Routes tasks to the appropriate agent."""

    @staticmethod
    async def classify_intent(query: str) -> tuple[AgentType, str]:
        """Use Orchestrator to classify intent and decide routing."""
        # In production, call orchestrator_agent to classify
        # For now, use simple keyword matching
        query_lower = query.lower()

        # Support keywords
        support_keywords = {
            "order", "cancel", "status", "invoice", "return",
            "complaint", "refund", "delivery", "tracking"
        }

        # Sales keywords
        sales_keywords = {
            "buy", "product", "phone", "tv", "recommend",
            "compare", "price", "budget", "discount", "feature",
            "spec", "warranty", "stock"
        }

        support_count = sum(1 for kw in support_keywords if kw in query_lower)
        sales_count = sum(1 for kw in sales_keywords if kw in query_lower)

        if support_count >= sales_count and support_count > 0:
            return AgentType.SUPPORT, "Order/Support Query"
        elif sales_count > 0:
            return AgentType.SALES, "Product Discovery/Sales Query"
        else:
            return AgentType.SUPPORT, "General Support"

    @staticmethod
    def get_agent_for_type(agent_type: AgentType):
        """Get the agent instance for the given type."""
        if agent_type == AgentType.ORCHESTRATOR:
            return orchestrator_agent
        elif agent_type == AgentType.SALES:
            return sales_agent
        elif agent_type == AgentType.SUPPORT:
            return support_agent
        return support_agent

    @staticmethod
    async def route_and_delegate(query: str) -> dict[str, Any]:
        """Route query to appropriate agent and execute."""
        agent_type, reason = await AgentRouter.classify_intent(query)
        agent = AgentRouter.get_agent_for_type(agent_type)

        return {
            "agent_type": agent_type.value,
            "routing_reason": reason,
            "agent": agent,
        }


class MultiAgentOrchestrator:
    """Orchestrates multi-agent task execution."""

    def __init__(self):
        self.router = AgentRouter()
        self.execution_trace = []

    async def execute(self, user_id: str, session_id: str, query: str) -> dict[str, Any]:
        """Execute a query across the multi-agent system."""
        # Classify and route
        routing_info = await self.router.route_and_delegate(query)

        trace_entry = {
            "query": query,
            "agent_selected": routing_info["agent_type"],
            "routing_reason": routing_info["routing_reason"],
        }

        self.execution_trace.append(trace_entry)

        return routing_info

    def get_execution_trace(self) -> list[dict[str, Any]]:
        """Get the execution trace for UI display."""
        return self.execution_trace
