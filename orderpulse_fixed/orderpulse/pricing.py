"""Order pricing, installment splitting, and cart averages (Fixed)."""


def split_installments(total_amount: float, num_installments: int) -> list[float]:
    """
    Split an order total into equal installment payments.

    Args:
        total_amount: Total payable amount in USD.
        num_installments: Number of billing installments.

    Returns:
        List of installment amounts.
    """
    if not isinstance(total_amount, (int, float)) or not isinstance(num_installments, int):
        raise TypeError("total_amount must be numeric and num_installments must be an integer.")
    if num_installments <= 0:
        raise ValueError("num_installments must be greater than zero.")
    installment = round(total_amount / num_installments, 2)
    return [installment] * num_installments


def average_unit_price(line_items: list[dict]) -> float:
    """
    Calculate the average unit price across cart line items.

    Args:
        line_items: List of line item dictionaries containing 'price'.

    Returns:
        Rounded average item price.
    """
    if not isinstance(line_items, list):
        raise TypeError("line_items must be a list of dictionaries.")
    if not line_items:
        return 0.0
    for item in line_items:
        if not isinstance(item, dict) or "price" not in item:
            raise ValueError("Each line item must be a dict containing 'price'.")
    total = sum(item["price"] for item in line_items)
    return round(total / len(line_items), 2)
