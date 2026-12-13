# Kiosk Quest (checkmate)

A FastAPI service with one route, `POST /order`, that returns order totals,
a discount and a prep-time estimate. This is a backend-only project.

## Run locally (Windows PowerShell, Python 3.10+)

```powershell
git clone https://github.com/Sampoorna12S/checkmate_kiosk_quest_speed_run.git
cd checkmate_kiosk_quest_speed_run
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m uvicorn app.main:app --reload
```

On macOS/Linux use `.venv/bin/python`.

Open http://127.0.0.1:8000/docs to try the API, or:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/order -ContentType "application/json" -Body '{"items":[{"item_id":1,"qty":2},{"item_id":3,"qty":1}]}'
```

Response:

```json
{"subtotal_cents":2297,"discount_cents":230,"total_cents":2067,
 "estimated_prep_seconds":180,"prep_schedule":[[1,180],[2,75]]}
```

## Run tests

```powershell
.venv\Scripts\python -m pytest -v
```

## Structure

| Path | Responsibility |
|---|---|
| `app/main.py` | Route and error handling |
| `app/schemas.py` | Request/response validation |
| `app/menu.py` | In-memory menu |
| `app/services/order.py` | Builds the order |
| `app/services/pricing.py` | Discount rule |
| `app/services/scheduling.py` | Tuple-based station scheduling |
| `tests/` | Unit and API tests |

## Decisions

- Money is integer cents; a half cent of discount rounds up.
- Station ties go to the lowest `station_id`, both when assigning and sorting.
- Both stations appear in `prep_schedule`, even with a load of 0.
- A repeated `item_id` is scheduled as a separate line.
- Invalid requests return 400 (not FastAPI's default 422) as `{"detail": "..."}`.
