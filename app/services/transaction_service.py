"""
交易相關商業邏輯。

這裡把邏輯從 API route 抽出，讓程式比較容易測試與維護。
"""

from datetime import date

from sqlalchemy.orm import Session

from app.models.transaction import Transaction
from app.models.user import User
from app.services.category_service import categorize_transaction


def create_transaction(
    db: Session,
    user: User,
    transaction_date: date,
    description: str,
    amount: float,
    category: str | None = None,
    source_file_id: int | None = None,
) -> Transaction:
    """
    建立交易。

    若 category 沒有指定，就根據 description 自動分類。
    """
    final_category = category or categorize_transaction(description)

    transaction = Transaction(
        user_id=user.id,
        date=transaction_date,
        description=description,
        amount=amount,
        category=final_category,
        source_file_id=source_file_id,
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction


def get_user_transactions(
    db: Session,
    user: User,
    limit: int = 100,
    offset: int = 0,
) -> list[Transaction]:
    """
    只查詢目前使用者自己的交易。

    這是 user-level data isolation 的核心。
    """
    return (
        db.query(Transaction)
        .filter(Transaction.user_id == user.id)
        .order_by(Transaction.date.desc(), Transaction.id.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )


def get_user_transaction_by_id(
    db: Session,
    user: User,
    transaction_id: int,
) -> Transaction | None:
    """
    根據 id 查詢交易，但必須同時檢查 user_id。
    這可避免 IDOR：使用者猜別人的 transaction_id。
    """
    return (
        db.query(Transaction)
        .filter(Transaction.id == transaction_id, Transaction.user_id == user.id)
        .first()
    )
