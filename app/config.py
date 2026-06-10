"""
集中管理設定。

目前為了初學者容易理解，設定保持簡單：
- DATABASE_URL：資料庫連線字串
- SECRET_KEY：JWT 簽章用的密鑰
"""

import os


DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./finance.db")

# 實務上應該使用環境變數，不應該把正式 secret 寫死在程式中。
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-me")

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24
