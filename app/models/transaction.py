"""
Transaction model。

每一筆交易一定屬於某個 user。
所有查詢都應該用 current_user.id 過濾，避免跨使用者讀取資料。
"""

from datetime import date

from sqlalchemy import Date, DateTime, Float, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True, nullable=False)

    date: Mapped[date] = mapped_column(Date, index=True, nullable=False)
    description: Mapped[str] = mapped_column(String(500), nullable=False)
    amount: Mapped[float] = mapped_column(Float, nullable=False)

    # category 可由系統自動分類，也可以由使用者手動修改。
    category: Mapped[str] = mapped_column(String(100), default="Uncategorized", index=True)

    source_file_id: Mapped[int | None] = mapped_column(ForeignKey("uploaded_files.id"), nullable=True)

    created_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())

    owner = relationship("User", back_populates="transactions")
    source_file = relationship("UploadedFile", back_populates="transactions")
