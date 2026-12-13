from app import calculate_total


def test_calculate_total_basic():
    assert calculate_total(100, 3) == 300


def test_calculate_total_zero_price():
    assert calculate_total(0, 5) == 0


def test_calculate_total_zero_quantity():
    assert calculate_total(50, 0) == 0


def test_calculate_total_decimal_values():
    assert calculate_total(7.5, 4) == 30.0


def test_calculate_total_negative_values():
    assert calculate_total(-10, 5) == -50
