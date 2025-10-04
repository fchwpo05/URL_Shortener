from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import List,Annotated
from . import models
from .database import engine, SessionLocal, get_db
from sqlalchemy.orm import Session
from contextlib import asynccontextmanager
from .routers import urls


@asynccontextmanager
async def lifespan(app: FastAPI):
    models.Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title="URL_Shortener", lifespan=lifespan)

app.include_router(urls.router)


# To run app go one directory up using cd .. and then run using ->  python -m uvicorn "URL_Shortener.main:app" --reload











