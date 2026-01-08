from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Repository(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    full_name: str
    description: Optional[str]
    stars: int
    notes: Optional[str]
    created_at: datetime = Field(default_factory=datetime.utcnow)
