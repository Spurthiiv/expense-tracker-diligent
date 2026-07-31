from datetime import date as date_type
from pydantic import BaseModel, Field


class ExpenseCreate(BaseModel):
    """Payload for creating a new expense. id is assigned by the server."""
    title: str = Field(..., min_length=1)
    amount: float = Field(..., gt=0)
    category: str = Field(..., min_length=1)
    date: date_type


class Expense(ExpenseCreate):
    """Full expense record, including server-assigned id."""
    id: int
