import re


def is_valid_order_id(order_id: str) -> bool:
    """
    Check whether an order ID follows the format ORD-1234.
    """

    pattern = r"^ORD-\d{4}$"

    return bool(re.fullmatch(pattern, order_id))
