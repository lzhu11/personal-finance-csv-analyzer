"""
資料庫連線與 session 管理。

本專案 MVP 使用 SQLite，因為：
1. 初學者容易啟動
2. 不需要額外安裝資料庫服務
3. 很適合 side project demo

未來可以把 DATABASE_URL 改成 PostgreSQL。
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import DATABASE_URL


connect_args = {}

# SQLite 需要 check_same_thread=False 才能在 FastAPI 測試與請求中穩定使用。
if DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}


engine = create_engine(DATABASE_URL, connect_args=connect_args)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


class Base(DeclarativeBase):
    pass


def get_db():
    """
    FastAPI dependency。

    每次 request 建立一個 DB session，request 結束後關閉。
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    建立所有資料表。

    為了降低初學者門檻，這裡不用 Alembic migration。
    真實產品建議改用 Alembic 管理資料庫版本。
    """
    # 匯入 model，確保 SQLAlchemy 知道有哪些資料表。
    from app.models.user import User  # noqa: F401
    from app.models.transaction import Transaction  # noqa: F401
    from app.models.uploaded_file import UploadedFile  # noqa: F401

    Base.metadata.create_all(bind=engine)
