"""
pytest 測試設定。

每個測試使用獨立的 in-memory SQLite database，
避免測試互相影響。
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base, get_db
from app.main import app


@pytest.fixture()
def client():
    test_engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
    )
    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine,
    )

    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as c:
        yield c

    app.dependency_overrides.clear()


def register_and_login(client, email="user@example.com", password="password123"):
    client.post(
        "/auth/register",
        json={"email": email, "password": password},
    )

    res = client.post(
        "/auth/login",
        data={"username": email, "password": password},
    )

    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
