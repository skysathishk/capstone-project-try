from __future__ import annotations

from typing import Any

from google.adk.tools import ToolContext

from src.config.settings import MCP_SIMULATE_FAILURE
from src.services.mcp_orders import McpServiceError
from src.services.mcp_orders import cancel_order as _cancel_order
from src.services.mcp_orders import get_invoice as _get_invoice
from src.services.mcp_orders import get_order_status as _get_order_status


def get_order_status(order_id: str, tool_context: ToolContext) -> dict[str, Any]:
	"""Return order status using the order service wrapper."""
	key = (order_id or "").strip().upper()
	if not key:
		return {"found": False, "error": "Order ID is required."}

	try:
		row = _get_order_status(key, simulate=MCP_SIMULATE_FAILURE)
		tool_context.state["last_order_id"] = key
		return {"found": True, **row}
	except McpServiceError as exc:
		return {"found": False, "code": exc.code, "error": "Order service is unavailable or order is invalid."}


def cancel_order(order_id: str, tool_context: ToolContext) -> dict[str, Any]:
	"""Cancel an order via the order service wrapper."""
	key = (order_id or "").strip().upper() or tool_context.state.get("last_order_id", "")
	if not key:
		return {"cancelled": False, "error": "Order ID is required to cancel an order."}

	try:
		result = _cancel_order(key, simulate=MCP_SIMULATE_FAILURE)
		tool_context.state["last_order_id"] = key
		tool_context.state["last_order_status"] = result.get("status")
		return result
	except McpServiceError as exc:
		return {
			"cancelled": False,
			"code": exc.code,
			"error": "Unable to cancel order right now. Please verify the ID or try again later.",
		}


def get_invoice(order_id: str, tool_context: ToolContext) -> dict[str, Any]:
	"""Return invoice details for an order via the order service wrapper."""
	key = (order_id or "").strip().upper() or tool_context.state.get("last_order_id", "")
	if not key:
		return {"found": False, "error": "Order ID is required to fetch invoice."}

	try:
		row = _get_invoice(key, simulate=MCP_SIMULATE_FAILURE)
		tool_context.state["last_order_id"] = key
		return {"found": True, **row}
	except McpServiceError as exc:
		return {"found": False, "code": exc.code, "error": "Invoice service is unavailable or order is invalid."}
