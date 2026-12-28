
from fastapi.testclient import TestClient
from sqlalchemy import inspect

from app.main import app
from app.database import engine


def test_root_endpoint():
    with TestClient(app) as client:
        response = client.get("/")

        assert response.status_code == 200

        data = response.json()

        assert data["application"] == "SecureBank Lab"
        assert data["version"] == "0.2.0"


def test_health_endpoint():
    with TestClient(app) as client:
        response = client.get("/health")

        assert response.status_code == 200

        data = response.json()

        assert data["status"] == "healthy"
        assert data["application"] == "SecureBank Lab"


def test_users_table_created():
    with TestClient(app):
        inspector = inspect(engine)
        tables = inspector.get_table_names()

        assert "users" in tables
