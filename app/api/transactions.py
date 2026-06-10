"""
Transaction API。
"""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.transaction import (
    TransactionCategoryUpdate,
    TransactionCreate,
    TransactionRead,
)
from app.security.dependencies import get_current_user
from app.services.transaction_service import (
    create_transaction,
    get_user_transaction_by_id,
    get_user_transactions,
)


router = APIRouter(prefix="/transactions", tags=["transactions"])


@router.post("", response_model=TransactionRead)
def create_transaction_api(
    payload: TransactionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    手動新增交易。
    """
    return create_transaction(
        db=db,
        user=current_user,
        transaction_date=payload.date,
        description=payload.description,
        amount=payload.amount,
        category=payload.category,
    )


@router.get("", response_model=list[TransactionRead])
def list_transactions(
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    列出目前使用者自己的交易。
    """
    return get_user_transactions(db=db, user=current_user, limit=limit, offset=offset)


@router.patch("/{transaction_id}/category", response_model=TransactionRead)
def update_transaction_category(
    transaction_id: int,
    payload: TransactionCategoryUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    修改交易分類。

    注意：查詢時會同時檢查 transaction_id 與 current_user.id。
    """
    transaction = get_user_transaction_by_id(db, current_user, transaction_id)

    if transaction is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transaction not found",
        )

    transaction.category = payload.category
    db.commit()
    db.refresh(transaction)

    return transaction


@router.delete("/{transaction_id}")
def delete_transaction(
    transaction_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    刪除交易。
    """
    transaction = get_user_transaction_by_id(db, current_user, transaction_id)

    if transaction is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transaction not found",
        )

    db.delete(transaction)
    db.commit()

    return {"deleted": True}
