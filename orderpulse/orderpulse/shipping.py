"""Shipping address normalization and batch dispatch helpers."""


def normalize_postal_code(postal_code: str, country_code: str) -> str:
    """
    Format a postal code with its ISO country prefix for carrier labels.

    Args:
        postal_code: Raw customer postal code.
        country_code: Two-letter country code.

    Returns:
        Normalized carrier label string.
    """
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
    batch_id = orders[0]["batch_id"]
    return {
        "batch_id": batch_id,
        "order_count": len(orders),
    }
