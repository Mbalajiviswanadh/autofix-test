import pytest
from cart import cart_total


def test_cart_total_single_qty():
    assert cart_total([{"price": 10.0, "qty": 1}], tax_rate=0.1) == 11.0


def test_cart_total_empty():
    assert cart_total([], tax_rate=0.1) == 0.0


def test_cart_total_negative():
    with pytest.raises(ValueError):
        cart_total([{"price": -1.0, "qty": 1}])