import pytest

from app.services.pricing import calculate_discount


@pytest.mark.parametrize(
    "subtotal, expected",
    [(1999, 0), (2000, 200), (2004, 200), (2005, 201), (2297, 230)],
)
def test_calculate_discount(subtotal, expected):
    assert calculate_discount(subtotal) == expected
