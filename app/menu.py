"""Hard-coded, in-memory menu."""

from dataclasses import dataclass


@dataclass(frozen=True)
class MenuItem:
    name: str
    price_cents: int
    prep_seconds: int


MENU: dict[int, MenuItem] = {
    1: MenuItem("Cheeseburger", 899, 90),
    2: MenuItem("Fries", 399, 60),
    3: MenuItem("Milkshake", 499, 75),
    4: MenuItem("Salad", 699, 45),
    5: MenuItem("Nuggets", 599, 80),
}
