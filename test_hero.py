import pytest
from m import apply_discount


@pytest.fixture
def cart():
    return [
        {"name": "Кітап", "price": 100},
        {"name": "Дәптер", "price": 20},
    ]


def test_cart_total(cart):        # фикстура атауы аргументтерде
    total = sum(item["price"] for item in cart)
    assert total == 120


def test_cart_len(cart):          # сол деректер, екінші тест
    assert len(cart) == 2


def test_cart_not_empty(cart):    # және үшіншісі
    assert len(cart) > 0

def test_apply_discount():
    assert apply_discount(100, 10) == 90
    