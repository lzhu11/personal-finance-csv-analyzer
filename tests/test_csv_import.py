from io import BytesIO

from tests.conftest import register_and_login


def test_csv_import_success(client):
    headers = register_and_login(client)

    csv_content = b"date,description,amount\n2026-01-01,Starbucks,-120\n2026-01-02,Salary,50000\n"

    res = client.post(
        "/imports/csv",
        headers=headers,
        files={"file": ("demo.csv", BytesIO(csv_content), "text/csv")},
    )

    assert res.status_code == 200
    assert res.json()["imported_count"] == 2

    list_res = client.get("/transactions", headers=headers)
    assert len(list_res.json()) == 2


def test_csv_import_missing_required_column(client):
    headers = register_and_login(client)

    csv_content = b"date,description\n2026-01-01,Starbucks\n"

    res = client.post(
        "/imports/csv",
        headers=headers,
        files={"file": ("bad.csv", BytesIO(csv_content), "text/csv")},
    )

    assert res.status_code == 400
    assert "Missing required columns" in res.json()["detail"]
