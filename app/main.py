"""
Personal Finance CSV Analyzer 主程式。

啟動方式：
    uvicorn app.main:app --reload

API docs:
    http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.api import analytics, auth, imports, risk, transactions
from app.database import init_db


app = FastAPI(
    title="Personal Finance CSV Analyzer",
    description="CSV transaction import, categorization, analytics, and anomaly detection.",
    version="0.1.0",
)


# 掛載 API routers
app.include_router(auth.router)
app.include_router(transactions.router)
app.include_router(imports.router)
app.include_router(analytics.router)
app.include_router(risk.router)


# 掛載靜態檔案與模板
app.mount("/static", StaticFiles(directory="app/frontend/static"), name="static")
templates = Jinja2Templates(directory="app/frontend/templates")


@app.on_event("startup")
def on_startup():
    """
    App 啟動時建立資料表。
    """
    init_db()


@app.get("/health")
def health_check():
    """
    健康檢查 endpoint。
    """
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    """
    基本前端首頁。
    """
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request):
    """
    Dashboard 頁面。

    實際資料由前端 JavaScript 呼叫 API 取得。
    """
    return templates.TemplateResponse("dashboard.html", {"request": request})
