def test_register_user_successfully(client):
    response = client.post(
        "/auth/register",
        json={
            "email": "newcustomer@example.com",
            "password": "SecureBankTest@123",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["email"] == "newcustomer@example.com"
    assert data["role"] == "customer"
    assert data["is_active"] is True
    assert "password_hash" not in data


def test_register_duplicate_email(client):
    user_data = {
        "email": "duplicate@example.com",
        "password": "SecureBankTest@123",
    }

    first_response = client.post(
        "/auth/register",
        json=user_data,
    )

    second_response = client.post(
        "/auth/register",
        json=user_data,
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_register_with_invalid_email(client):
    response = client.post(
        "/auth/register",
        json={
            "email": "invalid-email",
            "password": "SecureBankTest@123",
        },
    )

    assert response.status_code == 422


def test_register_with_short_password(client):
    response = client.post(
        "/auth/register",
        json={
            "email": "short@example.com",
            "password": "Short123",
        },
    )

    assert response.status_code == 422
