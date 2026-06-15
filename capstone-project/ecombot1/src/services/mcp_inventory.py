"""Mock FastMCP inventory service wrapper."""

from src.services.mcp_orders import McpServiceError

_INVENTORY = {
	"PROD-100": {"product_id": "PROD-100", "stock": 21, "status": "In Stock"},
	"PROD-101": {"product_id": "PROD-101", "stock": 0, "status": "Out of Stock"},
	"PROD-102": {"product_id": "PROD-102", "stock": 8, "status": "In Stock"},
}


def check_stock(product_id: str, simulate: str | None = None) -> dict:
	mode = (simulate or "none").lower()
	if mode == "timeout":
		raise McpServiceError(code="timeout", message="Inventory service request timed out.")
	if mode in {"500", "server_error"}:
		raise McpServiceError(code="server_error", message="Inventory service internal error.")

	key = product_id.strip().upper()
	if key not in _INVENTORY:
		raise McpServiceError(code="not_found", message=f"Product {key} was not found.")
	return dict(_INVENTORY[key])
