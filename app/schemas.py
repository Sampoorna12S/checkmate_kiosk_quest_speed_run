"""Request and response models."""

from pydantic import BaseModel, Field, StrictInt


class OrderLine(BaseModel):
    # StrictInt rejects "2", 2.0 and true instead of silently converting them.
    item_id: StrictInt
    qty: StrictInt = Field(gt=0)


class OrderRequest(BaseModel):
    items: list[OrderLine] = Field(min_length=1)


class OrderResponse(BaseModel):
    subtotal_cents: int
    discount_cents: int
    total_cents: int
    estimated_prep_seconds: int
    prep_schedule: list[tuple[int, int]]


class ErrorResponse(BaseModel):
    detail: str
