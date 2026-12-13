"""Pricing rules. All money is in integer cents."""

DISCOUNT_THRESHOLD_CENTS = 2000
DISCOUNT_PERCENT = 10


def calculate_discount(subtotal_cents: int) -> int:
    """Return the discount, rounded to the nearest cent (halves round up)."""
    if subtotal_cents < DISCOUNT_THRESHOLD_CENTS:
        return 0
    # Integer maths avoids float error and Python's round-half-to-even.
    return (subtotal_cents * DISCOUNT_PERCENT + 50) // 100
