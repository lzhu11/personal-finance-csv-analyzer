"""
Risk / anomaly API。
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.security.dependencies import get_current_user
from app.services.risk_service import get_anomalies


router = APIRouter(prefix="/risk", tags=["risk"])


@router.get("/anomalies")
def anomalies(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_anomalies(db, current_user)
