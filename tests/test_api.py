# tests/test_api.py
from unittest.mock import AsyncMock, patch
from fastapi.testclient import TestClient
from myproject.main import app
from myproject.database import create_db_and_tables

# Ensure DB tables exist
create_db_and_tables()

client = TestClient(app)

@patch("myproject.api.fetch_github_repo", new_callable=AsyncMock)
def test_create_and_get_repo(mock_fetch):
    mock_fetch.return_value = {
        "name": "fastapi",
        "full_name": "tiangolo/fastapi",
        "description": "FastAPI framework",
        "stargazers_count": 50000,
    }

    payload = {"owner": "tiangolo", "repo": "fastapi"}
    response = client.post("/repos", json=payload)

    # Now it should be 201
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "fastapi"
    assert data["full_name"] == "tiangolo/fastapi"


def test_get_nonexistent_repo():
    response = client.get("/repos/999")
    assert response.status_code == 404
