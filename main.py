from main import add


def add(a, b):
    return a + b


# test_main.py — бір қарапайым тест


def test_add():
    assert add(2, 3) == 5
