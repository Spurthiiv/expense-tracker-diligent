# AI Notes

This document explains how AI tools were used while building this project,
what was checked/changed, and what was deliberately not used.

> **Fill this in with your own words before submitting.** Diligent said a
> generic AI_NOTES.md costs marks even with solid code — be specific about
> what you actually did.

## 1. Which parts were AI-generated vs. written by me

| Part | AI-generated | Written / modified by me |
|---|---|---|
| Project scaffold (folder structure, `models.py`, `storage.py`, `main.py`) | ✅ Initial version | |
| Test suite (`tests/test_api.py`) | ✅ Initial version | |
| README.md | ✅ Initial draft | |
| _(add rows as you make changes)_ | | |

*Example of what to add here once you've worked on it:*
- *"I changed the `date` field validation in `models.py` to reject future
  dates, since the assignment implies these are past expenses."*
- *"I rewrote the error message in `delete_expense` to be more specific."*

## 2. What I validated, tested, or changed, and why

- Ran `pytest tests/ -v` — all 11 tests passed on a clean environment.
- Manually smoke-tested the live server with `curl` for add / list / total /
  delete to confirm the endpoints behave as documented (not just that tests
  pass in isolation).
- Found and fixed a bug in the original AI-generated `storage.py`: the
  `clear()` test helper tried to write to `data/expenses.json` before the
  `data/` directory existed, causing a `FileNotFoundError` on a fresh
  checkout. Fixed by calling `_ensure_data_file()` before writing.
- *(Add anything else you check, change, or decide to test further — e.g.
  edge cases like duplicate categories, decimal precision, concurrent
  writes, etc.)*

## 3. AI suggestions I did not use, and why

*(Fill in honestly. Examples of the kind of thing that belongs here:)*
- *"AI suggested using SQLite instead of a JSON file — I kept JSON since
  the assignment explicitly says no database is required and it's simpler
  to review."*
- *"AI suggested adding authentication — out of scope for this assignment,
  skipped it."*
- *(If you didn't reject anything, say so explicitly rather than leaving
  this section blank — an empty section reads the same as not having
  reviewed the output at all.)*
