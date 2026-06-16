from __future__ import annotations

import json
from typing import Any

from google.adk.tools import ToolContext

from src.config.settings import MCP_SIMULATE_FAILURE, PRODUCTS_JSON
from src.services.mcp_inventory import check_stock as _check_stock
from src.services.mcp_orders import McpServiceError


def _load_products() -> list[dict[str, Any]]:
	with open(PRODUCTS_JSON, "r", encoding="utf-8") as f:
		data = json.load(f)
	return data if isinstance(data, list) else []


def lookup_product(query: str, tool_context: ToolContext) -> dict[str, Any]:
	"""Find products by ID or fuzzy text match over local catalog."""
	q = (query or "").strip().lower()
	if not q:
		return {"found": False, "error": "Product query is required."}

	rows = _load_products()
	matches = []
	for row in rows:
		pid = str(row.get("product_id", "")).lower()
		name = str(row.get("name", "")).lower()
		desc = str(row.get("description", "")).lower()
		if q in pid or q in name or q in desc:
			matches.append(row)

	if not matches:
		return {"found": False, "error": f"No matching product found for '{query}'."}

	first = matches[0]
	tool_context.state["last_product_id"] = first.get("product_id", "")
	tool_context.state["last_product_name"] = first.get("name", "")
	return {"found": True, "count": len(matches), "products": matches[:3]}


def check_stock(product_id: str, tool_context: ToolContext) -> dict[str, Any]:
	"""Check inventory through the inventory service wrapper."""
	key = (product_id or "").strip().upper() or tool_context.state.get("last_product_id", "")
	if not key:
		return {"found": False, "error": "Product ID is required to check stock."}

	try:
		row = _check_stock(key, simulate=MCP_SIMULATE_FAILURE)
		tool_context.state["last_product_id"] = key
		return {"found": True, **row}
	except McpServiceError as exc:
		return {
			"found": False,
			"code": exc.code,
			"error": "Inventory service is unavailable or product is invalid.",
		}


def save_customer_name(name: str, tool_context: ToolContext) -> dict[str, Any]:
	"""Persist customer name in session state for multi-turn memory."""
	cleaned = (name or "").strip()
	if not cleaned:
		return {"saved": False, "error": "Name cannot be empty."}
	tool_context.state["customer_name"] = cleaned
	return {"saved": True, "customer_name": cleaned}


def get_session_summary(tool_context: ToolContext) -> dict[str, Any]:
	"""Return current support session memory snapshot."""
	return {
		"customer_name": tool_context.state.get("customer_name", "unknown"),
		"last_order_id": tool_context.state.get("last_order_id", "none"),
		"last_order_status": tool_context.state.get("last_order_status", "unknown"),
		"last_product_id": tool_context.state.get("last_product_id", "none"),
		"last_product_name": tool_context.state.get("last_product_name", "unknown"),
	}
