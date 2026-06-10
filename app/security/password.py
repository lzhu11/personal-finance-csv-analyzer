"""
密碼處理。

重點：
- 不要儲存明文密碼
- 註冊時把密碼 hash 後存進 DB
- 登入時驗證使用者輸入密碼是否符合 hash
"""

from passlib.context import CryptContext


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """回傳密碼 hash。"""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """驗證明文密碼是否符合已儲存的 hash。"""
    return pwd_context.verify(plain_password, hashed_password)
