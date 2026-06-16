from __future__ import annotations

import json

from src.config.settings import FAQ_JSON, PRODUCTS_JSON


def build_catalog_snapshot() -> dict:
	"""Build a lightweight index snapshot for local demos.

	This intentionally avoids external vector DB setup so local runs remain simple.
	"""
	with open(PRODUCTS_JSON, "r", encoding="utf-8") as f:
		products = json.load(f)
	with open(FAQ_JSON, "r", encoding="utf-8") as f:
		faqs = json.load(f)

	return {
		"product_count": len(products),
		"faq_count": len(faqs),
		"status": "ready",
	}
