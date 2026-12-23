import pytest
from calculator import average, calculate_discount


def test_calculate_discount_basic():
    assert calculate_discount(200.0, 10.0) == 180.0


def test_calculate_discount_zero():
    assert calculate_discount(99.99, 0.0) == 99.99


def test_average():
    assert average([10, 20, 30]) == 20.0


def test_average_empty():
    with pytest.raises(ValueError):
        average([])