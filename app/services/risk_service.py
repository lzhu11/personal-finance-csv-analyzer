"""
簡單異常支出偵測。

規則：
- 只看支出 amount < 0
- 計算使用者所有支出的平均值
- 單筆支出若大於平均支出 2 倍，就標記為異常

注意：
這不是財務建議，也不是風險評分，只是可解釋的資料提示。
"""

from sqlalchemy.orm import Session

from app.models.transaction import Transaction
from app.models.user import User


def get_anomalies(db: Session, user: User) -> list[dict]:
    """
    找出異常支出。
    """
    expense_transactions = (
        db.query(Transaction)
        .filter(Transaction.user_id == user.id, Transaction.amount < 0)
        .all()
    )

    if not expense_transactions:
        return []

    expense_amounts = [abs(tx.amount) for tx in expense_transactions]
    average_expense = sum(expense_amounts) / len(expense_amounts)
    threshold = average_expense * 2

    anomalies = []

    for tx in expense_transactions:
        spending = abs(tx.amount)
        if spending > threshold:
            anomalies.append(
                {
                    "id": tx.id,
                    "date": tx.date.isoformat(),
                    "description": tx.description,
                    "amount": spending,
                    "category": tx.category,
                    "reason": (
                        f"Spending {spending:.2f} is higher than 2x "
                        f"the average expense {average_expense:.2f}"
                    ),
                }
            )

    return sorted(anomalies, key=lambda item: item["amount"], reverse=True)
