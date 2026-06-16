from __future__ import annotations

import json
import os
from dataclasses import dataclass


@dataclass
class McpServiceError(Exception):
    code: str
    message: str


BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
ORDERS_JSON = os.path.join(os.path.dirname(__file__), "data", "orders.json")

def _load_orders() -> dict:
    with open(ORDERS_JSON, "r", encoding="utf-8") as f:
        orders = json.load(f)
    return {order["order_id"]: order for order in orders}


def _maybe_fail(simulate: str | None) -> None:
    mode = (simulate or "none").lower()
    if mode == "timeout":
        raise McpServiceError(code="timeout", message="Order service request timed out.")
    if mode in {"500", "server_error"}:
        raise McpServiceError(code="server_error", message="Order service internal error.")


def get_order_status(order_id: str, simulate: str | None = None) -> dict:
    _maybe_fail(simulate)
    orders = _load_orders()
    key = order_id.strip().upper()
    if key not in orders:
        raise McpServiceError(code="not_found", message=f"Order {key} was not found.")
    return dict(orders[key])


def cancel_order(order_id: str, simulate: str | None = None) -> dict:
    _maybe_fail(simulate)
    orders = _load_orders()
    key = order_id.strip().upper()
    if key not in orders:
        raise McpServiceError(code="not_found", message=f"Order {key} was not found.")

    row = orders[key]
    if row["status"] == "Cancelled":
        raise McpServiceError(code="invalid_state", message=f"Order {key} is already cancelled.")

    row["status"] = "Cancelled"
    row["eta"] = "n/a"
    return {"order_id": key, "cancelled": True, "status": row["status"]}


def get_invoice(order_id: str, simulate: str | None = None) -> dict:
    _maybe_fail(simulate)
    orders = _load_orders()
    key = order_id.strip().upper()
    if key not in orders:
        raise McpServiceError(code="not_found", message=f"Order {key} was not found.")
    invoice_id = orders[key]["invoice_id"]
    return {
        "order_id": key,
        "invoice_id": invoice_id,
        "invoice_url": f"https://billing.example.com/invoices/{invoice_id}",
    }