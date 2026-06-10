"""
CSV 匯入 API。
"""

from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.security.dependencies import get_current_user
from app.services.csv_import_service import import_transactions_from_csv


router = APIRouter(prefix="/imports", tags=["imports"])


@router.post("/csv")
async def import_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    上傳並匯入 CSV。
    """
    return await import_transactions_from_csv(db=db, user=current_user, file=file)
