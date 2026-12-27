"""Pydantic request and response schemas."""
from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, Field


class ExpenseBase(BaseModel):
    title: str = Field(..., min_length=2, max_length=100, examples=["Monthly internet"])
    amount: float = Field(..., gt=0, le=100000000, examples=[799.0])
    category: str = Field(..., min_length=2, max_length=50, examples=["Utilities"])
    expense_date: date = Field(default_factory=date.today)
    notes: Optional[str] = Field(default=None, max_length=500)


class ExpenseCreate(ExpenseBase):
    """Fields required to create an expense."""


class ExpenseUpdate(ExpenseBase):
    """Fields required to replace an existing expense."""


class ExpenseResponse(ExpenseBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class CategorySummary(BaseModel):
    category: str
    total: float
    count: int


class ExpenseSummary(BaseModel):
    total_expenses: int
    total_amount: float
    categories: list[CategorySummary]
