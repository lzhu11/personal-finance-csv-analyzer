"""
Transaction 相關 schema。
"""

from datetime import date

from pydantic import BaseModel, Field


class TransactionCreate(BaseModel):
    date: date
    description: str = Field(min_length=1, max_length=500)
    amount: float
    category: str | None = None


class TransactionRead(BaseModel):
    id: int
    date: date
    description: str
    amount: float
    category: str

    model_config = {"from_attributes": True}


class TransactionCategoryUpdate(BaseModel):
    category: str = Field(min_length=1, max_length=100)
