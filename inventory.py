def paginate(items: list, page: int = 1, page_size: int = 10) -> list:
    """Return a slice of items for a 1-indexed page number."""
    if page < 1:
        raise ValueError("page must be >= 1")
    if page_size < 1:
        raise ValueError("page_size must be >= 1")
    start = (page - 1) * page_size
    return items[start : start + page_size]


def restock(stock: dict[str, int], sku: str, quantity: int) -> dict[str, int]:
    """Return a new stock dictionary with quantity added to sku."""
    if quantity < 0:
        raise ValueError("quantity cannot be negative")
    updated = dict(stock)
    updated[sku] = updated.get(sku, 0) + quantity
    return updated