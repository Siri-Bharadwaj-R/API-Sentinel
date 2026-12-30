import os


JWT_ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 30


def get_jwt_secret() -> str:
    secret = os.getenv("SECUREBANK_JWT_SECRET")

    if not secret:
        raise RuntimeError(
            "SECUREBANK_JWT_SECRET environment variable is not configured."
        )

    if len(secret) < 32:
        raise RuntimeError(
            "SECUREBANK_JWT_SECRET must contain at least 32 characters."
        )

    return secret
