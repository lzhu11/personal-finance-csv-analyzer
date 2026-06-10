from io import BytesIO

from tests.conftest import register_and_login


def import_demo_data(client, headers):
    csv_content = (
        b"date,description,amount\n"
        b"2026-01-01,Starbucks,-120\n"
        b"2026-01-02,Uber,-260\n"
        b"2026-01-03,Apple Store,-32000\n"
        b"2026-01-04,Salary,50000\n"
    )

    return client.post(
        "/imports/csv",
        headers=headers,
        files={"file": ("demo.csv", BytesIO(csv_content), "text/csv")},
    )


def test_category_breakdown(client):
    headers = register_and_login(client)
    import_demo_data(client, headers)

    res = client.get("/analytics/category-breakdown", headers=headers)

    assert res.status_code == 200
    categories = {item["category"] for item in res.json()}
    assert "Food" in categories
    assert "Transport" in categories
    assert "Shopping" in categories


def test_anomaly_detection(client):
    headers = register_and_login(client)
    import_demo_data(client, headers)

    res = client.get("/risk/anomalies", headers=headers)

    assert res.status_code == 200
    descriptions = [item["description"] for item in res.json()]
    assert "Apple Store" in descriptions
