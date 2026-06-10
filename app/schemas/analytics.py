"""
Analytics response schema。
"""

from pydantic import BaseModel


class MonthlySpending(BaseModel):
    month: str
    total_spending: float


class CategoryBreakdown(BaseModel):
    category: str
    total_spending: float


class TopExpense(BaseModel):
    id: int
    date: str
    description: str
    amount: float
    category: str
