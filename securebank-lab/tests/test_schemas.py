
import pytest
from pydantic import ValidationError

from app.schemas import UserCreate, UserResponse


def test_valid_user_registration():
    user = UserCreate(
        email="customer@example.com",
        password="SecureBankTest@123",
    )

    assert user.email == "customer@example.com"
    assert user.password == "SecureBankTest@123"


def test_invalid_email_is_rejected():
    with pytest.raises(ValidationError):
        UserCreate(
            email="not-an-email",
            password="SecureBankTest@123",
        )


def test_short_password_is_rejected():
    with pytest.raises(ValidationError):
        UserCreate(
            email="customer@example.com",
            password="Short123",
        )


def test_user_response_excludes_password_hash():
    user = UserResponse(
        id=1,
        email="customer@example.com",
        role="customer",
        is_active=True,
    )

    response_data = user.model_dump()

    assert "password_hash" not in response_data
    assert response_data["email"] == "customer@example.com"


def test_valid_user_login():
    from app.schemas import UserLogin

    user = UserLogin(
        email="customer@example.com",
        password="SecureBankTest@123",
    )

    assert user.email == "customer@example.com"
    assert user.password == "SecureBankTest@123"


def test_empty_login_password_is_rejected():
    from app.schemas import UserLogin

    with pytest.raises(ValidationError):
        UserLogin(
            email="customer@example.com",
            password="",
        )
