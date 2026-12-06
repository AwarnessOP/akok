def apply_discount(price: int | float, percent: int | float) -> float:
    return price - price * percent / 100
