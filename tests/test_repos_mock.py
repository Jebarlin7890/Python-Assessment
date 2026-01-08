from unittest.mock import patch

# Mock GitHub API call
@patch("myproject.crud.fetch_github_repo")
def test_create_repo_mock(mock_fetch, client):
    mock_fetch.return_value = {
        "name": "fastapi",
        "full_name": "fastapi/fastapi",
        "description": "FastAPI framework",
        "stargazers_count": 50000,
    }
    payload = {"owner": "fastapi", "repo": "fastapi"}
    response = client.post("/repos", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "fastapi"
