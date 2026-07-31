# Smart Expense Tracker API

A REST API for managing personal expenses, built with **FastAPI**. Data is
persisted to a local JSON file (`data/expenses.json`), created automatically
on first run — no database setup required.

## Features

- `POST /expenses` — add an expense (`title`, `amount`, `category`, `date`)
- `GET /expenses` — view all expenses
- `GET /expenses?category=Food` — filter expenses by category
- `GET /expenses/total` — total of all expenses
- `GET /expenses/total?category=Food` — total for one category
- `GET /expenses/total-by-category` — totals broken down by every category
- `DELETE /expenses/{id}` — delete an expense by id
- Interactive API docs auto-generated at `/docs` (Swagger UI)

## Requirements

- Python 3.10+

## Install

```bash
pip install -r requirements.txt
```

## Run the server

```bash
uvicorn src.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.
Interactive docs: `http://127.0.0.1:8000/docs`

## Run the tests

```bash
pytest tests/ -v
```

Tests use FastAPI's `TestClient` and reset the data store before/after each
test, so they can be run repeatedly without leftover state.

## Project structure

```
expense-tracker/
  README.md
  AI_NOTES.md
  requirements.txt
  src/
    main.py       # FastAPI app and route definitions
    models.py      # Pydantic models (Expense, ExpenseCreate)
    storage.py      # JSON file-backed data store
  tests/
    test_api.py    # pytest test suite covering all endpoints
```

## Example usage

```bash
# Add an expense
curl -X POST http://127.0.0.1:8000/expenses \
  -H "Content-Type: application/json" \
  -d '{"title": "Coffee", "amount": 150, "category": "Food", "date": "2026-07-01"}'

# View all expenses
curl http://127.0.0.1:8000/expenses

# Filter by category
curl "http://127.0.0.1:8000/expenses?category=Food"

# Total (overall)
curl http://127.0.0.1:8000/expenses/total

# Total by category
curl http://127.0.0.1:8000/expenses/total-by-category

# Delete an expense
curl -X DELETE http://127.0.0.1:8000/expenses/1
```
