# Personal Finance CSV Analyzer

一個適合初學者完成、可放履歷的 Python FastAPI side project。

本專案支援：

- 使用者註冊 / 登入
- 密碼雜湊
- JWT 驗證
- SQLite 資料庫
- CSV 交易資料匯入
- 固定格式 CSV 驗證
- 交易分類
- 使用者資料隔離
- 月支出統計
- 分類支出統計
- 最大支出列表
- 簡單異常支出偵測
- 基本 HTML 前端
- pytest 測試
- Docker 啟動

## 專案定位

這不是投資建議系統，也不是金融風控產品。  
它是一個工程練習專案，用來展示：

- REST API 設計
- 資料庫建模
- 身份驗證
- CSV 資料處理
- 使用者資料隔離
- 測試
- Docker 化
- 可展示的基本前端

## 技術棧

- Python 3.11
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- passlib + bcrypt
- python-jose
- Jinja2
- pytest
- Docker

## 專案結構

```text
personal-finance-csv-analyzer/
  app/
    main.py
    config.py
    database.py
    api/
    models/
    schemas/
    services/
    security/
    frontend/
  tests/
  sample_data/
  Dockerfile
  docker-compose.yml
  requirements.txt
  README.md
```

## CSV 格式

只支援固定格式：

```csv
date,description,amount
2026-01-01,Starbucks,-120
2026-01-02,Salary,50000
2026-01-03,Uber,-260
```

欄位說明：

| 欄位 | 說明 |
|---|---|
| date | 日期，格式 YYYY-MM-DD |
| description | 交易描述 |
| amount | 金額，支出為負數，收入為正數 |

## 本機啟動

### 方式一：直接用 Python

```bash
python -m venv .venv
source .venv/bin/activate  # Windows 請用 .venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

打開：

```text
http://127.0.0.1:8000
```

API 文件：

```text
http://127.0.0.1:8000/docs
```

### 方式二：Docker

```bash
docker compose up --build
```

## 測試

```bash
pytest
```

## Demo 帳號流程

1. 打開首頁
2. 註冊帳號
3. 登入
4. 上傳 `sample_data/demo_transactions.csv`
5. 查看 dashboard、交易列表與異常支出

## API 摘要

```text
GET    /health

POST   /auth/register
POST   /auth/login
GET    /auth/me

POST   /transactions
GET    /transactions
PATCH  /transactions/{transaction_id}/category
DELETE /transactions/{transaction_id}

POST   /imports/csv

GET    /analytics/monthly-spending
GET    /analytics/category-breakdown
GET    /analytics/top-expenses

GET    /risk/anomalies
```

## 安全設計

- 密碼使用 bcrypt hash，不儲存明文密碼
- API 透過 JWT 驗證 current user
- 交易資料 query 都以 current_user.id 過濾
- 不信任前端傳來的 user_id
- CSV 上傳限制副檔名
- CSV 欄位與資料格式會被驗證
- 測試包含跨使用者存取控制

## 已知限制

- 只支援固定 CSV 格式
- 分類是關鍵字規則，不是機器學習
- 異常偵測是簡單規則，不是財務建議
- SQLite 適合學習與 demo，不適合高併發正式環境
- 前端只做基本展示，不追求 UI 複雜度

## 履歷寫法範例

- Built a Python FastAPI web application that imports transaction CSV files, stores user-scoped financial records, and generates monthly spending and category-based analytics.
- Implemented authentication, password hashing, protected routes, and user-level data isolation to prevent unauthorized access to transaction records.
- Designed a CSV validation and processing pipeline with rule-based expense categorization and explainable anomaly detection for unusually large transactions.
- Wrote pytest tests for authentication, CSV import validation, analytics logic, and cross-user access control; containerized the app with Docker for reproducible local setup.
