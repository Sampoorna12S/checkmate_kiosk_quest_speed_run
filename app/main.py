"""HTTP layer."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.schemas import OrderRequest, OrderResponse, ErrorResponse
from app.services.order import UnknownItemError, create_order

app = FastAPI(title="Kiosk Quest")


def bad_request(message: str) -> JSONResponse:
    return JSONResponse(status_code=400, content={"detail": message})


@app.exception_handler(RequestValidationError)
def handle_validation_error(_: Request, exc: RequestValidationError) -> JSONResponse:
    # FastAPI returns 422 by default; the spec requires 400.
    messages = []
    for error in exc.errors():
        if error["type"] == "json_invalid":
            return bad_request("body: invalid JSON")
        field = ".".join(str(part) for part in error["loc"][1:]) or "body"
        messages.append(f"{field}: {error['msg']}")
    return bad_request("; ".join(messages))


@app.exception_handler(UnknownItemError)
def handle_unknown_item(_: Request, exc: UnknownItemError) -> JSONResponse:
    return bad_request(str(exc))


@app.post("/order", response_model=OrderResponse,  responses={400: {"model": ErrorResponse}})
def post_order(order: OrderRequest) -> OrderResponse:
    return create_order(order.items)


default_openapi = app.openapi


def openapi_without_422() -> dict:
    """Hide FastAPI's automatic 422, since this API returns 400 instead."""
    schema = default_openapi()
    for path in schema["paths"].values():
        for operation in path.values():
            operation["responses"].pop("422", None)
    return schema


app.openapi = openapi_without_422
