import json
import os

from src.services.mcp_orders import McpServiceError

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
INVENTORY_JSON = os.path.join(os.path.dirname(__file__), "data", "inventory.json")


def _load_inventory() -> dict:
    with open(INVENTORY_JSON, "r", encoding="utf-8") as f:
        return json.load(f)


def check_stock(product_id: str, simulate: str | None = None) -> dict:
    mode = (simulate or "none").lower()
    if mode == "timeout":
        raise McpServiceError(code="timeout", message="Inventory service request timed out.")
    if mode in {"500", "server_error"}:
        raise McpServiceError(code="server_error", message="Inventory service internal error.")

    inventory = _load_inventory()
    key = product_id.strip().upper()
    if key not in inventory:
        raise McpServiceError(code="not_found", message=f"Product {key} was not found.")
    return dict(inventory[key])