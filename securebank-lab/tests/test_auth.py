
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

from app.auth import get_current_user
from app.main import app
from app.models import User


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


def test_login_user_successfully(client):
    user_data = {
        "email": "loginuser@example.com",
        "password": "SecureBankTest@123",
    }

    registration_response = client.post(
        "/auth/register",
        json=user_data,
    )

    assert registration_response.status_code == 201

    login_response = client.post(
        "/auth/login",
        json=user_data,
    )

    assert login_response.status_code == 200

    data = login_response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_with_wrong_password(client):
    client.post(
        "/auth/register",
        json={
            "email": "wrongpassword@example.com",
            "password": "SecureBankTest@123",
        },
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "wrongpassword@example.com",
            "password": "IncorrectPassword@123",
        },
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password."


def test_login_with_unknown_email(client):
    response = client.post(
        "/auth/login",
        json={
            "email": "unknown@example.com",
            "password": "SecureBankTest@123",
        },
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password."


def create_protected_test_client():
    test_app = FastAPI()

    @test_app.get("/protected")
    def protected_route(
        current_user: User = Depends(get_current_user),
    ):
        return {"email": current_user.email}

    test_app.dependency_overrides = app.dependency_overrides.copy()

    return TestClient(test_app)


def test_get_current_user_returns_authenticated_user(client):
    email = "alice@example.com"
    password = "AliceSecure@123"

    registration_response = client.post(
        "/auth/register",
        json={
            "email": email,
            "password": password,
        },
    )

    assert registration_response.status_code == 201

    login_response = client.post(
        "/auth/login",
        json={
            "email": email,
            "password": password,
        },
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    protected_client = create_protected_test_client()

    response = protected_client.get(
        "/protected",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json()["email"] == email


def test_get_current_user_rejects_invalid_token(client):
    protected_client = create_protected_test_client()

    response = protected_client.get(
        "/protected",
        headers={"Authorization": "Bearer invalid-token"},
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Could not validate credentials."


def test_get_current_user_rejects_missing_token(client):
    protected_client = create_protected_test_client()

    response = protected_client.get("/protected")

    assert response.status_code == 401
