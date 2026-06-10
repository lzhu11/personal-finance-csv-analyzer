"""
異常支出 response schema。
"""

from pydantic import BaseModel


class AnomalyRead(BaseModel):
    id: int
    date: str
    description: str
    amount: float
    category: str
    reason: str
