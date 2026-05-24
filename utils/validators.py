from typing import Any


def is_positive_number(value: Any) -> bool:
    try:
        return float(value) > 0
    except (TypeError, ValueError):
        return False


def normalize_symbol(symbol: str) -> str:
    return symbol.strip().upper()
