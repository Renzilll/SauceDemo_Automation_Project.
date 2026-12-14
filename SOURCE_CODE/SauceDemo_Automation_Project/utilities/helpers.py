"""Reusable helper functions."""
import re
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP

from config import config


def parse_money(text: str) -> float:
    """'Item total: $39.98' -> 39.98"""
    match = re.search(r"\$(\d+(?:\.\d+)?)", text)
    if not match:
        raise ValueError(f"No money value found in: {text!r}")
    return float(match.group(1))


def expected_totals(prices):
    """Return (subtotal, tax, total) as floats for a list of item prices."""
    subtotal = sum(Decimal(str(p)) for p in prices)
    tax = (subtotal * Decimal(config.TAX_RATE)).quantize(Decimal("0.01"), ROUND_HALF_UP)
    return float(subtotal), float(tax), float(subtotal + tax)


def safe_filename(text: str, limit: int = 120) -> str:
    return re.sub(r"[^\w.\-]+", "_", text)[-limit:]


def timestamp() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S_%f")
