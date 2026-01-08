# tests/conftest.py
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import text
from myproject.main import app
from myproject.database import get_session

# DB cleanup fixture (runs automatically before each test)
@pytest.fixture(autouse=True)
def clear_db():
    session = next(get_session())
    try:
        session.execute(text("DELETE FROM repository"))
        session.commit()
        yield
    finally:
        session.close()

# Client fixture for FastAPI tests
@pytest.fixture
def client():
    return TestClient(app)
