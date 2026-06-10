from tests.conftest import register_and_login


def test_create_and_list_transaction(client):
    headers = register_and_login(client)

    create_res = client.post(
        "/transactions",
        headers=headers,
        json={
            "date": "2026-01-01",
            "description": "Starbucks",
            "amount": -120,
        },
    )

    assert create_res.status_code == 200
    assert create_res.json()["category"] == "Food"

    list_res = client.get("/transactions", headers=headers)

    assert list_res.status_code == 200
    assert len(list_res.json()) == 1


def test_user_cannot_access_other_user_transaction(client):
    user_a_headers = register_and_login(client, "a@example.com", "password123")
    user_b_headers = register_and_login(client, "b@example.com", "password123")

    create_res = client.post(
        "/transactions",
        headers=user_a_headers,
        json={
            "date": "2026-01-01",
            "description": "Uber",
            "amount": -260,
        },
    )
    transaction_id = create_res.json()["id"]

    # 使用者 B 嘗試修改使用者 A 的交易，應該失敗。
    res = client.patch(
        f"/transactions/{transaction_id}/category",
        headers=user_b_headers,
        json={"category": "Hacked"},
    )

    assert res.status_code == 404
