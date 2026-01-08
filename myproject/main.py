from contextlib import asynccontextmanager
from fastapi import FastAPI
from myproject.database import create_db_and_tables
from myproject.api import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(title="GitHub Repo Tracker", lifespan=lifespan)
app.include_router(router)
