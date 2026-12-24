import pytest
from inventory import paginate, restock


def test_paginate_invalid():
    with pytest.raises(ValueError):
        paginate([1, 2], page=0)
    with pytest.raises(ValueError):
        paginate([1, 2], page=1, page_size=0)


def test_paginate():
    assert paginate([1, 2, 3, 4, 5], page=1, page_size=2) == [1, 2]
    assert paginate([1, 2, 3, 4, 5], page=2, page_size=2) == [3, 4]
    assert paginate([1, 2, 3, 4, 5], page=3, page_size=2) == [5]


def test_restock():
    assert restock({"apple": 2}, "apple", 3) == {"apple": 5}
    assert restock({"apple": 2}, "banana", 4) == {"apple": 2, "banana": 4}