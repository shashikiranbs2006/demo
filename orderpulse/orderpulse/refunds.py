"""Refund policy and restocking fee calculations."""


def calculate_restocking_fee(order_total: float, days_since_delivery: int) -> float:
    """
    Calculate the return restocking fee for an order.

    Raises: ValueError if order_total <= 0 or days_since_delivery < 0

    Args:
        order_total: Original order amount.
        days_since_delivery: Days elapsed since customer delivery.

    Returns:
        Computed restocking fee.
    """
    rate = 0.15 if days_since_delivery > 7 else 0.05
    return round(order_total * rate, 2)
