import json
from pathlib import Path
from threading import Lock
from typing import List, Optional

from src.models import Expense

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "expenses.json"

_lock = Lock()


def _ensure_data_file() -> None:
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]")


def _read_all_raw() -> list:
    _ensure_data_file()
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def _write_all_raw(items: list) -> None:
    with open(DATA_FILE, "w") as f:
        json.dump(items, f, indent=2, default=str)


class ExpenseStore:
    """Thin wrapper around a JSON file acting as the data store."""

    def get_all(self) -> List[Expense]:
        with _lock:
            raw = _read_all_raw()
        return [Expense(**item) for item in raw]

    def get_next_id(self) -> int:
        items = _read_all_raw()
        if not items:
            return 1
        return max(item["id"] for item in items) + 1

    def add(self, expense: Expense) -> Expense:
        with _lock:
            items = _read_all_raw()
            items.append(json.loads(expense.model_dump_json()))
            _write_all_raw(items)
        return expense

    def delete(self, expense_id: int) -> bool:
        with _lock:
            items = _read_all_raw()
            filtered = [item for item in items if item["id"] != expense_id]
            if len(filtered) == len(items):
                return False
            _write_all_raw(filtered)
        return True

    def filter_by_category(self, category: str) -> List[Expense]:
        return [
            e for e in self.get_all()
            if e.category.lower() == category.lower()
        ]

    def clear(self) -> None:
        """Test helper: wipe all data."""
        with _lock:
            _ensure_data_file()
            _write_all_raw([])


store = ExpenseStore()
