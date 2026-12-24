def cart_total(items: list[dict], tax_rate: float = 0.0) -> float:
    """Compute total price across cart items ({'price': float, 'qty': int}) plus tax_rate (e.g. 0.1 for 10%)."""
    if tax_rate < 0:
        raise ValueError("tax_rate cannot be negative")
    subtotal = 0.0
    for item in items:
        price = item["price"]
        qty = item.get("qty", 1)
        if price < 0 or qty < 0:
            raise ValueError("price and qty must be non-negative")
        subtotal += price
    return round(subtotal * (1 + tax_rate), 2)