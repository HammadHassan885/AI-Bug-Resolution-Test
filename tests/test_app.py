from app import calculate_total


def test_calculate_total_basic():
    assert calculate_total(100, 3) == 103


def test_calculate_total_zero_first_number():
    assert calculate_total(0, 5) == 5


def test_calculate_total_zero_second_number():
    assert calculate_total(50, 0) == 50


def test_calculate_total_decimal_values():
    assert calculate_total(7.5, 4) == 11.5


def test_calculate_total_negative_values():
    assert calculate_total(-10, 5) == -5
