from unittest.mock import MagicMock

from src.tools.order_tools import cancel_order, get_invoice, get_order_status
from src.tools.product_tools import check_stock, lookup_product, save_customer_name


def _ctx(initial: dict | None = None) -> MagicMock:
    ctx = MagicMock()
    ctx.state = initial or {}
    return ctx


def test_get_order_status_success() -> None:
    result = get_order_status("ORD-001", _ctx())
    assert result["found"] is True
    assert result["order_id"] == "ORD-001"


def test_get_order_status_not_found() -> None:
    result = get_order_status("ORD-FAKE99", _ctx())
    assert result["found"] is False
    assert "error" in result


def test_cancel_order_invalid_state() -> None:
    result = cancel_order("ORD-003", _ctx())
    assert result["cancelled"] is False


def test_get_invoice_success() -> None:
    result = get_invoice("ORD-001", _ctx())
    assert result["found"] is True
    assert result["invoice_id"] == "INV-001"


def test_lookup_product_success() -> None:
    result = lookup_product("galaxy", _ctx())
    assert result["found"] is True
    assert result["count"] >= 1


def test_check_stock_success() -> None:
    result = check_stock("PROD-100", _ctx())
    assert result["found"] is True
    assert result["stock"] >= 0


def test_save_customer_name_state_write() -> None:
    ctx = _ctx()
    result = save_customer_name("Priya", ctx)
    assert result["saved"] is True
    assert ctx.state["customer_name"] == "Priya"
