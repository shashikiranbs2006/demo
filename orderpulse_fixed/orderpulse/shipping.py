"""Shipping address normalization and batch dispatch helpers (Fixed)."""


def normalize_postal_code(postal_code: str, country_code: str) -> str:
    """
    Format a postal code with its ISO country prefix for carrier labels.

    Args:
        postal_code: Raw customer postal code.
        country_code: Two-letter country code.

    Returns:
        Normalized carrier label string.
    """
    if not isinstance(postal_code, str) or not isinstance(country_code, str):
        raise TypeError("postal_code and country_code must be strings.")
    cleaned = postal_code.strip().upper()
    region = country_code.strip().upper()
    return f"{region}-{cleaned}"


def build_dispatch_batch(orders: list[dict]) -> dict:
    """
    Create a warehouse dispatch manifest from queued orders.

    Args:
        orders: List of order payloads with 'batch_id'.

    Returns:
        Batch summary dictionary.
    """
    if not isinstance(orders, list):
        raise TypeError("orders must be a list of dictionaries.")
    if not orders:
        return {"batch_id": None, "order_count": 0}
    first = orders[0]
    if not isinstance(first, dict) or "batch_id" not in first:
        raise ValueError("Each order must be a dict containing 'batch_id'.")
    return {
        "batch_id": first["batch_id"],
        "order_count": len(orders),
    }
