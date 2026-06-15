"""Mock FastMCP order service wrappers."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class McpServiceError(Exception):
	code: str
	message: str


_ORDERS = {
	"ORD-001": {
		"order_id": "ORD-001",
		"status": "Shipped",
		"eta": "2026-06-14",
		"customer": "Priya",
		"invoice_id": "INV-001",
	},
	"ORD-002": {
		"order_id": "ORD-002",
		"status": "Processing",
		"eta": "2026-06-16",
		"customer": "Rahul",
		"invoice_id": "INV-002",
	},
	"ORD-003": {
		"order_id": "ORD-003",
		"status": "Cancelled",
		"eta": "n/a",
		"customer": "Asha",
		"invoice_id": "INV-003",
	},
}


def _maybe_fail(simulate: str | None) -> None:
	mode = (simulate or "none").lower()
	if mode == "timeout":
		raise McpServiceError(code="timeout", message="Order service request timed out.")
	if mode in {"500", "server_error"}:
		raise McpServiceError(code="server_error", message="Order service internal error.")


def get_order_status(order_id: str, simulate: str | None = None) -> dict:
	_maybe_fail(simulate)
	key = order_id.strip().upper()
	if key not in _ORDERS:
		raise McpServiceError(code="not_found", message=f"Order {key} was not found.")
	return dict(_ORDERS[key])


def cancel_order(order_id: str, simulate: str | None = None) -> dict:
	_maybe_fail(simulate)
	key = order_id.strip().upper()
	if key not in _ORDERS:
		raise McpServiceError(code="not_found", message=f"Order {key} was not found.")

	row = _ORDERS[key]
	if row["status"] == "Cancelled":
		raise McpServiceError(code="invalid_state", message=f"Order {key} is already cancelled.")

	row["status"] = "Cancelled"
	row["eta"] = "n/a"
	return {"order_id": key, "cancelled": True, "status": row["status"]}


def get_invoice(order_id: str, simulate: str | None = None) -> dict:
	_maybe_fail(simulate)
	key = order_id.strip().upper()
	if key not in _ORDERS:
		raise McpServiceError(code="not_found", message=f"Order {key} was not found.")
	invoice_id = _ORDERS[key]["invoice_id"]
	return {
		"order_id": key,
		"invoice_id": invoice_id,
		"invoice_url": f"https://billing.example.com/invoices/{invoice_id}",
	}
