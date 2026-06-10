"""
CSV 匯入服務。

本 MVP 只支援固定欄位：
- date
- description
- amount

這樣做的原因：
- 範圍可控
- 錯誤處理簡單
- 初學者可以完成
"""

import csv
from datetime import datetime
from io import StringIO

from fastapi import HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.models.uploaded_file import UploadedFile
from app.models.user import User
from app.services.transaction_service import create_transaction


REQUIRED_COLUMNS = {"date", "description", "amount"}


def _parse_date(value: str):
    """解析 YYYY-MM-DD 日期。"""
    return datetime.strptime(value.strip(), "%Y-%m-%d").date()


def _parse_amount(value: str) -> float:
    """解析金額。"""
    return float(value.strip())


async def import_transactions_from_csv(
    db: Session,
    user: User,
    file: UploadFile,
) -> dict:
    """
    匯入 CSV 並建立交易資料。

    失敗時會丟 HTTPException。
    """
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only .csv files are supported",
        )

    raw_bytes = await file.read()

    try:
        content = raw_bytes.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="CSV must be UTF-8 encoded",
        )

    reader = csv.DictReader(StringIO(content))

    if reader.fieldnames is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="CSV file is empty or missing header row",
        )

    normalized_columns = {name.strip() for name in reader.fieldnames}
    missing_columns = REQUIRED_COLUMNS - normalized_columns

    if missing_columns:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Missing required columns: {sorted(missing_columns)}",
        )

    uploaded_file = UploadedFile(
        user_id=user.id,
        filename=file.filename,
        row_count=0,
        status="processed",
    )
    db.add(uploaded_file)
    db.commit()
    db.refresh(uploaded_file)

    imported_count = 0
    errors: list[str] = []

    for row_number, row in enumerate(reader, start=2):
        try:
            transaction_date = _parse_date(row["date"])
            description = row["description"].strip()
            amount = _parse_amount(row["amount"])

            if not description:
                raise ValueError("description cannot be empty")

            create_transaction(
                db=db,
                user=user,
                transaction_date=transaction_date,
                description=description,
                amount=amount,
                source_file_id=uploaded_file.id,
            )
            imported_count += 1

        except Exception as exc:
            errors.append(f"row {row_number}: {str(exc)}")

    uploaded_file.row_count = imported_count

    if errors:
        uploaded_file.status = "partial_failed"
        uploaded_file.error_message = "; ".join(errors[:5])
    else:
        uploaded_file.status = "processed"

    db.commit()

    return {
        "filename": file.filename,
        "imported_count": imported_count,
        "error_count": len(errors),
        "errors": errors[:10],
    }
