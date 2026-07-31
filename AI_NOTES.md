# AI Notes

This document explains how AI tools were used while building this project.

## 1. Which parts were AI-generated vs. written by me

- The initial project scaffold — `src/main.py`, `src/models.py`, `src/storage.py`,
  the test suite in `tests/test_api.py`, and the README — was generated with
  AI assistance (Claude).
- I reviewed every file, ran the app and the tests locally, and validated
  the behavior end-to-end before treating it as done (see section 2).
- I did not write the FastAPI/Pydantic boilerplate by hand, but I understand
  what each endpoint does and can explain the request/response flow for
  every route (add, list, filter, total, total-by-category, delete).

## 2. What I validated, tested, or changed, and why

- Ran `pytest tests/ -v` on a clean checkout — all 11 tests passed
  (covers add, list, filter by category, case-insensitive filtering,
  totals overall and by category, delete, and delete-nonexistent → 404).
- Started the server with `uvicorn src.main:app --reload` and manually
  tested every endpoint through the auto-generated Swagger UI at `/docs`:
  - Added an expense via POST /expenses and confirmed a `201` response
    with an auto-assigned `id`.
  - Confirmed the expense persisted by fetching it back with GET /expenses.
  - Confirmed the JSON file storage (`data/expenses.json`) survives across
    requests, since data isn't wiped on each call.
- **Found and fixed a real bug**: the AI-generated `clear()` helper in
  `storage.py` (used to reset data between tests) tried to write to
  `data/expenses.json` before the `data/` folder existed, causing a
  `FileNotFoundError` on a fresh checkout. Fixed by ensuring the data file
  exists (`_ensure_data_file()`) before writing in `clear()`.
- Confirmed the README's install/run/test commands work exactly as written
  on a clean checkout (no assumed local state).

## 3. AI suggestions I did not use, and why

- No database was used, per the assignment's explicit instruction that
  in-memory or a local JSON file is sufficient — kept it simple with a
  JSON file rather than adding SQLite, which wasn't needed for this scope.
- Did not add authentication/authorization, since it's out of scope for
  this assignment.
- Did not pursue more than one bonus feature (Swagger docs came for free
  via FastAPI's auto-generated `/docs`, so no extra bonus was added on
  top of that).