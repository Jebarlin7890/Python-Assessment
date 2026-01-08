import httpx
from fastapi import HTTPException
from sqlmodel import Session
from .models import Repository

GITHUB_API = "https://api.github.com/repos"

async def fetch_github_repo(owner: str, repo: str):
    headers = {
        "User-Agent": "FastAPI-App",
        "Accept": "application/vnd.github+json",
    }

    async with httpx.AsyncClient(timeout=15, follow_redirects=True) as client:
        response = await client.get(
            f"{GITHUB_API}/{owner}/{repo}",
            headers=headers
        )

        print("GITHUB STATUS:", response.status_code)
        print("GITHUB BODY:", response.text)

        if response.status_code == 404:
            raise HTTPException(status_code=404, detail="Repo not found on GitHub")

        if response.status_code == 403:
            raise HTTPException(
                status_code=403,
                detail="GitHub blocked the request (rate limit / network)"
            )

        response.raise_for_status()
        return response.json()

# async def fetch_github_repo(owner: str, repo: str):
#     async with httpx.AsyncClient(timeout=10) as client:
#         response = await client.get(f"{GITHUB_API}/{owner}/{repo}")
#         response.raise_for_status()
#         return response.json()

def create_repo(session: Session, data: dict):
    repo = Repository(**data)
    session.add(repo)
    session.commit()
    session.refresh(repo)
    return repo
