from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from .database import get_session
from .schemas import RepoCreate, RepoUpdate, RepoResponse
from .crud import fetch_github_repo, create_repo
from .models import Repository

router = APIRouter()

@router.post("/repos", response_model=RepoResponse, status_code=201)
async def add_repo(payload: RepoCreate, session: Session = Depends(get_session)):
    try:
        github_data = await fetch_github_repo(payload.owner, payload.repo)
    except Exception:
        raise HTTPException(status_code=404, detail="GitHub repository not found")

    repo_data = {
        "name": github_data["name"],
        "full_name": github_data["full_name"],
        "description": github_data["description"],
        "stars": github_data["stargazers_count"],
    }

    return create_repo(session, repo_data)

@router.get("/repos/{repo_id}", response_model=RepoResponse)
def get_repo(repo_id: int, session: Session = Depends(get_session)):
    repo = session.get(Repository, repo_id)
    if not repo:
        raise HTTPException(status_code=404, detail="Repo not found")
    return repo

@router.put("/repos/{repo_id}", response_model=RepoResponse)
def update_repo(repo_id: int, payload: RepoUpdate, session: Session = Depends(get_session)):
    repo = session.get(Repository, repo_id)
    if not repo:
        raise HTTPException(status_code=404, detail="Repo not found")

    repo.notes = payload.notes
    session.commit()
    session.refresh(repo)
    return repo

@router.delete("/repos/{repo_id}", status_code=204)
def delete_repo(repo_id: int, session: Session = Depends(get_session)):
    repo = session.get(Repository, repo_id)
    if not repo:
        raise HTTPException(status_code=404, detail="Repo not found")

    session.delete(repo)
    session.commit()
