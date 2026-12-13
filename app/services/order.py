"""Turns order lines into totals and a prep schedule."""

from app.menu import MENU
from app.schemas import OrderLine, OrderResponse
from app.services.pricing import calculate_discount
from app.services.scheduling import build_prep_schedule


class UnknownItemError(ValueError):
    def __init__(self, item_id: int):
        super().__init__(f"item_id {item_id} does not exist")


def create_order(lines: list[OrderLine]) -> OrderResponse:
    subtotal = 0
    line_preps = []

    for line in lines:
        item = MENU.get(line.item_id)
        if item is None:
            raise UnknownItemError(line.item_id)
        subtotal += item.price_cents * line.qty
        line_preps.append(item.prep_seconds * line.qty)

    discount = calculate_discount(subtotal)
    schedule = build_prep_schedule(line_preps)

    return OrderResponse(
        subtotal_cents=subtotal,
        discount_cents=discount,
        total_cents=subtotal - discount,
        estimated_prep_seconds=schedule[0][1],  # busiest station is first
        prep_schedule=schedule,
    )
