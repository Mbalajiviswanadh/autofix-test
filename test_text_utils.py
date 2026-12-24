import pytest
from text_utils import slugify, truncate


def test_slugify_basic():
    assert slugify("Hello World") == "hello-world"


def test_truncate_short():
    assert truncate("hello", 10) == "hello"


def test_truncate_long():
    assert truncate("hello world", 8) == "hello..."


def test_truncate_negative():
    with pytest.raises(ValueError):
        truncate("hello", -1)