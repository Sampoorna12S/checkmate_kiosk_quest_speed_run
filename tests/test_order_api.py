import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_order():
    body = {"items": [{"item_id": 1, "qty": 2}, {"item_id": 3, "qty": 1}]}

    response = client.post("/order", json=body)

    assert response.status_code == 200
    assert response.json() == {
        "subtotal_cents": 2297,
        "discount_cents": 230,
        "total_cents": 2067,
        "estimated_prep_seconds": 180,
        "prep_schedule": [[1, 180], [2, 75]],
    }


def test_prep_schedule_is_sorted_by_load():
    body = {"items": [{"item_id": 4, "qty": 1}, {"item_id": 1, "qty": 2}]}

    response = client.post("/order", json=body)

    assert response.json()["prep_schedule"] == [[2, 180], [1, 45]]


@pytest.mark.parametrize(
    "body",
    [
        {},
        {"items": []},
        {"items": [{"item_id": 1, "qty": 0}]},
        {"items": [{"item_id": 1, "qty": -1}]},
        {"items": [{"item_id": 1, "qty": 1.5}]},
        {"items": [{"item_id": 1, "qty": "2"}]},
        {"items": [{"item_id": 1, "qty": True}]},
        {"items": [{"item_id": 99, "qty": 1}]},
    ],
)
def test_invalid_order_returns_400(body):
    response = client.post("/order", json=body)

    assert response.status_code == 400
    assert response.json()["detail"]


def test_malformed_json_returns_400():
    response = client.post(
        "/order",
        content="{bad",
        headers={"Content-Type": "application/json"},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "body: invalid JSON"
