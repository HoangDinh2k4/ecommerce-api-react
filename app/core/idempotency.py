"""Simple in-memory idempotency cache for order creation."""

from typing import Any

idempotency_cache: dict[str, Any] = {}
