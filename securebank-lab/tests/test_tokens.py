import jwt
import pytest

from app.tokens import create_access_token, decode_access_token


def test_access_token_creation():
    token = create_access_token("1")

    assert isinstance(token, str)
    assert len(token) > 0


def test_access_token_contains_user_identifier():
    token = create_access_token("42")

    payload = decode_access_token(token)

    assert payload["sub"] == "42"


def test_access_token_contains_expiration():
    token = create_access_token("1")

    payload = decode_access_token(token)

    assert "exp" in payload
    assert "iat" in payload


def test_invalid_token_is_rejected():
    with pytest.raises(jwt.InvalidTokenError):
        decode_access_token("this.is.not.a.valid.jwt")


def test_token_signed_with_wrong_secret_is_rejected(monkeypatch):
    token = create_access_token("1")

    monkeypatch.setenv(
        "SECUREBANK_JWT_SECRET",
        "a-completely-different-secret-123456789",
    )

    with pytest.raises(jwt.InvalidTokenError):
        decode_access_token(token)
