import pytest
from fastapi.testclient import TestClient

from src.main import app
from src.storage import store


@pytest.fixture(autouse=True)
def clean_store():
    """Ensure every test starts with an empty data file."""
    store.clear()
    yield
    store.clear()


client = TestClient(app)


def _add_sample(title="Coffee", amount=150.0, category="Food", date="2026-07-01"):
    return client.post(
        "/expenses",
        json={"title": title, "amount": amount, "category": category, "date": date},
    )


def test_root():
    resp = client.get("/")
    assert resp.status_code == 200


def test_add_expense():
    resp = _add_sample()
    assert resp.status_code == 201
    body = resp.json()
    assert body["title"] == "Coffee"
    assert body["amount"] == 150.0
    assert body["category"] == "Food"
    assert "id" in body


def test_add_expense_invalid_amount_rejected():
    resp = client.post(
        "/expenses",
        json={"title": "Bad", "amount": -10, "category": "Food", "date": "2026-07-01"},
    )
    assert resp.status_code == 422


def test_view_all_expenses():
    _add_sample(title="Coffee")
    _add_sample(title="Bus Ticket", amount=30.0, category="Transport")
    resp = client.get("/expenses")
    assert resp.status_code == 200
    assert len(resp.json()) == 2


def test_filter_by_category():
    _add_sample(title="Coffee", category="Food")
    _add_sample(title="Bus Ticket", amount=30.0, category="Transport")
    _add_sample(title="Lunch", amount=200.0, category="Food")

    resp = client.get("/expenses", params={"category": "Food"})
    assert resp.status_code == 200
    results = resp.json()
    assert len(results) == 2
    assert all(e["category"] == "Food" for e in results)


def test_filter_by_category_case_insensitive():
    _add_sample(title="Coffee", category="Food")
    resp = client.get("/expenses", params={"category": "food"})
    assert len(resp.json()) == 1


def test_total_overall():
    _add_sample(amount=100.0)
    _add_sample(amount=250.5)
    resp = client.get("/expenses/total")
    assert resp.status_code == 200
    assert resp.json()["total"] == 350.5


def test_total_by_specific_category():
    _add_sample(amount=100.0, category="Food")
    _add_sample(amount=50.0, category="Transport")
    _add_sample(amount=25.0, category="Food")
    resp = client.get("/expenses/total", params={"category": "Food"})
    assert resp.json()["total"] == 125.0


def test_total_by_category_breakdown():
    _add_sample(amount=100.0, category="Food")
    _add_sample(amount=50.0, category="Transport")
    _add_sample(amount=25.0, category="Food")
    resp = client.get("/expenses/total-by-category")
    data = resp.json()
    assert data["Food"] == 125.0
    assert data["Transport"] == 50.0


def test_delete_expense():
    add_resp = _add_sample()
    expense_id = add_resp.json()["id"]

    del_resp = client.delete(f"/expenses/{expense_id}")
    assert del_resp.status_code == 204

    get_resp = client.get("/expenses")
    assert len(get_resp.json()) == 0


def test_delete_nonexistent_expense_returns_404():
    resp = client.delete("/expenses/9999")
    assert resp.status_code == 404
