"""
Analytics API。
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.security.dependencies import get_current_user
from app.services.analytics_service import (
    get_category_breakdown,
    get_monthly_spending,
    get_top_expenses,
)


router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/monthly-spending")
def monthly_spending(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_monthly_spending(db, current_user)


@router.get("/category-breakdown")
def category_breakdown(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_category_breakdown(db, current_user)


@router.get("/top-expenses")
def top_expenses(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_top_expenses(db, current_user)
