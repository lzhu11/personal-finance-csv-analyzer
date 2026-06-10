"""
分析服務。

只針對「支出」做分析。
在本專案中：
- amount < 0 代表支出
- amount > 0 代表收入
"""

from collections import defaultdict

from sqlalchemy.orm import Session

from app.models.transaction import Transaction
from app.models.user import User


def get_monthly_spending(db: Session, user: User) -> list[dict]:
    """
    依月份統計總支出。

    SQLite 日期函數可用 strftime，但為了讓初學者容易理解，
    這裡先用 Python 聚合。
    """
    transactions = (
        db.query(Transaction)
        .filter(Transaction.user_id == user.id, Transaction.amount < 0)
        .all()
    )

    monthly_totals = defaultdict(float)

    for tx in transactions:
        month = tx.date.strftime("%Y-%m")
        monthly_totals[month] += abs(tx.amount)

    return [
        {"month": month, "total_spending": round(total, 2)}
        for month, total in sorted(monthly_totals.items())
    ]


def get_category_breakdown(db: Session, user: User) -> list[dict]:
    """
    依分類統計總支出。
    """
    transactions = (
        db.query(Transaction)
        .filter(Transaction.user_id == user.id, Transaction.amount < 0)
        .all()
    )

    category_totals = defaultdict(float)

    for tx in transactions:
        category_totals[tx.category] += abs(tx.amount)

    return [
        {"category": category, "total_spending": round(total, 2)}
        for category, total in sorted(category_totals.items(), key=lambda item: item[1], reverse=True)
    ]


def get_top_expenses(db: Session, user: User, limit: int = 10) -> list[dict]:
    """
    取得最大支出。
    """
    transactions = (
        db.query(Transaction)
        .filter(Transaction.user_id == user.id, Transaction.amount < 0)
        .order_by(Transaction.amount.asc())
        .limit(limit)
        .all()
    )

    return [
        {
            "id": tx.id,
            "date": tx.date.isoformat(),
            "description": tx.description,
            "amount": abs(tx.amount),
            "category": tx.category,
        }
        for tx in transactions
    ]
