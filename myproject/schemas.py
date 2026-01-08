from pydantic import BaseModel
from typing import Optional

class RepoCreate(BaseModel):
    owner: str
    repo: str

class RepoUpdate(BaseModel):
    notes: Optional[str]

class RepoResponse(BaseModel):
    id: int
    name: str
    full_name: str
    description: Optional[str]
    stars: int
    notes: Optional[str]

    class Config:
        from_attributes = True
