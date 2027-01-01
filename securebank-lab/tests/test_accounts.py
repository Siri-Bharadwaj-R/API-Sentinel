def register_and_login(client, email):
    password = "SecureBankTest@123"

    registration = client.post(
        "/auth/register",
        json={
            "email": email,
            "password": password,
        },
    )

    assert registration.status_code == 201

    login = client.post(
        "/auth/login",
        json={
            "email": email,
            "password": password,
        },
    )

    assert login.status_code == 200

    return login.json()["access_token"]


def test_create_account_successfully(client):
    token = register_and_login(
        client,
        "accountowner@example.com",
    )

    response = client.post(
        "/accounts/",
        json={"account_type": "savings"},
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["account_type"] == "savings"
    assert data["balance"] == "0.00"
    assert data["currency"] == "INR"
    assert data["is_active"] is True
    assert "account_number" in data
    assert "owner_id" not in data


def test_create_account_requires_authentication(client):
    response = client.post(
        "/accounts/",
        json={"account_type": "savings"},
    )

    assert response.status_code == 401


def test_create_account_rejects_invalid_account_type(client):
    token = register_and_login(
        client,
        "invalidaccount@example.com",
    )

    response = client.post(
        "/accounts/",
        json={"account_type": "premium"},
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 422
    
def test_user_can_view_own_accounts(client):
    token = register_and_login(
        client,
        "alice_accounts@example.com",
    )

    client.post(
        "/accounts/",
        json={"account_type": "savings"},
        headers={"Authorization": f"Bearer {token}"},
    )

    response = client.get(
        "/accounts/",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["account_type"] == "savings"


def test_user_cannot_view_another_users_accounts(client):
    alice_token = register_and_login(
        client,
        "alice_isolation@example.com",
    )

    bob_token = register_and_login(
        client,
        "bob_isolation@example.com",
    )

    # Alice creates her own account.
    client.post(
        "/accounts/",
        json={"account_type": "savings"},
        headers={"Authorization": f"Bearer {alice_token}"},
    )

    # Bob creates his own account.
    client.post(
        "/accounts/",
        json={"account_type": "current"},
        headers={"Authorization": f"Bearer {bob_token}"},
    )

    # Alice should only see Alice's account.
    alice_response = client.get(
        "/accounts/",
        headers={"Authorization": f"Bearer {alice_token}"},
    )

    # Bob should only see Bob's account.
    bob_response = client.get(
        "/accounts/",
        headers={"Authorization": f"Bearer {bob_token}"},
    )

    assert alice_response.status_code == 200
    assert bob_response.status_code == 200

    assert len(alice_response.json()) == 1
    assert len(bob_response.json()) == 1

    assert alice_response.json()[0]["account_type"] == "savings"
    assert bob_response.json()[0]["account_type"] == "current"

    assert (
        alice_response.json()[0]["account_number"]
        != bob_response.json()[0]["account_number"]
    )