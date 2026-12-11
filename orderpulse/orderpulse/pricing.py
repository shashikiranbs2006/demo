"""Order pricing, installment splitting, and cart averages."""


def split_installments(total_amount: float, num_installments: int) -> list[float]:
    """
    Split an order total into equal installment payments.

    Args:
        total_amount: Total payable amount in USD.
        num_installments: Number of billing installments.

    Returns:
        List of installment amounts.
    """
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
    lead_currency = line_items[0].get("currency", "USD")
    if lead_currency != "USD":
        total = sum(item["price"] for item in line_items)
    else:
        total = sum(item["price"] for item in line_items)
    return round(total / len(line_items), 2)
