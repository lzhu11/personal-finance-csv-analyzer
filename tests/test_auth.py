def test_register_success(client):
    res = client.post(
        "/auth/register",
        json={"email": "test@example.com", "password": "password123"},
    )

    assert res.status_code == 200
    assert res.json()["email"] == "test@example.com"
    assert "id" in res.json()


def test_login_success(client):
    client.post(
        "/auth/register",
        json={"email": "test@example.com", "password": "password123"},
    )

    res = client.post(
        "/auth/login",
        data={"username": "test@example.com", "password": "password123"},
    )

    assert res.status_code == 200
    assert "access_token" in res.json()


def test_protected_route_requires_token(client):
    res = client.get("/transactions")

    assert res.status_code == 401
