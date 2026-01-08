1. Project Title

    GitHub Repository API

2. Project Description    

    This is a FastAPI application that fetches GitHub repository details
    and stores them in a database. It supports creating, reading,
    updating, and deleting repository records.

3. Features

   Fetch repository data from GitHub API
   Store repository details in database
   Update notes for a repository
   Delete repository records
   Fully tested with pytest
   Dockerized setup

4. Tech Stack

    Python 3.13
    FastAPI
    SQLModel
    PostgreSQL
    HTTPX
    Pytest
    Docker 

5. Project Structure

   PYTHON ASSESSMENT/
    ├── main.py
    ├── database.py
    ├── models.py
    ├── schemas.py
    ├── crud.py
    ├── routes.py
    tests/
    ├── test_api.py
    ├── test_repos_mock.py
    Dockerfile
    docker-compose.yml
    README.md

6. How to Run the Project

   Without Docker Run Locally    

    venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn app.main:app --reload
   
   Open: http://127.0.0.1:8000/docs

   With Docker: docker-compose up --build

7. API Endpoints


    API Endpoints

    POST /repos  
    Fetch and store a GitHub repository

    Request:
    ```json
    {
    "owner": "tiangolo",
    "repo": "fastapi"
    }
