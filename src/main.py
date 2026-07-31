from typing import Optional

from fastapi import FastAPI, HTTPException, Query

from src.models import Expense, ExpenseCreate
from src.storage import store

app = FastAPI(
    title="Smart Expense Tracker API",
    description="A simple REST API to manage personal expenses.",
    version="1.0.0",
)


@app.get("/")
def root():
    return {"message": "Smart Expense Tracker API is running"}


@app.post("/expenses", response_model=Expense, status_code=201)
def add_expense(payload: ExpenseCreate):
    """Add a new expense. id is auto-assigned."""
    new_expense = Expense(id=store.get_next_id(), **payload.model_dump())
    return store.add(new_expense)


@app.get("/expenses", response_model=list[Expense])
def get_expenses(category: Optional[str] = Query(None, description="Filter by category")):
    """View all expenses, optionally filtered by category."""
    if category:
        return store.filter_by_category(category)
    return store.get_all()


@app.get("/expenses/total")
def get_total(category: Optional[str] = Query(None, description="Total for a specific category")):
    """Calculate total expenses overall, or for one category if provided."""
    if category:
        items = store.filter_by_category(category)
        return {"category": category, "total": round(sum(e.amount for e in items), 2)}
    return {"total": round(sum(e.amount for e in store.get_all()), 2)}


@app.get("/expenses/total-by-category")
def get_total_by_category():
    """Calculate totals broken down by every category."""
    totals: dict[str, float] = {}
    for e in store.get_all():
        totals[e.category] = totals.get(e.category, 0) + e.amount
    return {cat: round(total, 2) for cat, total in totals.items()}


@app.delete("/expenses/{expense_id}", status_code=204)
def delete_expense(expense_id: int):
    """Delete an expense by id."""
    deleted = store.delete(expense_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Expense with id {expense_id} not found")
    return None
