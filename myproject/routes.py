from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from .database import get_session
from .schemas import RepositoryCreate, RepositoryUpdate, RepositoryResponse
from .models import Repository
from .crud import fetch_github_repo, create_repository

router = APIRouter()

@router.post("/repositories", response_model=RepositoryResponse, status_code=status.HTTP_201_CREATED)
async def create_repo(payload: RepositoryCreate, session: Session = Depends(get_session)):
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

    return create_repository(session, repo_data)

@router.get("/repositories/{repo_id}", response_model=RepositoryResponse)
def get_repo(repo_id: int, session: Session = Depends(get_session)):
    repo = session.get(Repository, repo_id)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    return repo

@router.put("/repositories/{repo_id}", response_model=RepositoryResponse)
def update_repo(repo_id: int, payload: RepositoryUpdate, session: Session = Depends(get_session)):
    repo = session.get(Repository, repo_id)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")

    repo.notes = payload.notes
    session.commit()
    session.refresh(repo)
    return repo

@router.delete("/repositories/{repo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_repo(repo_id: int, session: Session = Depends(get_session)):
    repo = session.get(Repository, repo_id)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")

    session.delete(repo)
    session.commit()
