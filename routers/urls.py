from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from typing import List,Annotated
from ..database import get_db
from .. import crud
from .. import schemas

BASE_DOMAIN = "http://localhost:8000"
router = APIRouter()
db_dependency = Annotated[Session, Depends(get_db)]


@router.post('/URL_Shortner')
async def create_ShortenedURL(body: schemas.Shorten_Request, db : db_dependency):
    url_record , already_Exists = crud.Shortened_URL(db, original_URL=str(body.url))
    
    return schemas.Shorten_Response(
        short_url=f"{BASE_DOMAIN}/s/{url_record.short_code}",
        short_code=url_record.short_code,
        original_url=url_record.original_url,
        already_Exists = already_Exists
    )


@router.get("/s/{short_code}")
def redirect(short_code: str, db: db_dependency):
    url_record = crud.get_url_by_code(db, short_code)
    if not url_record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Short code not found")
    crud.increment_clicks(db, url_record)
    return RedirectResponse(url_record.original_url)


@router.get("/stats/{short_code}", response_model=schemas.Stats_Response)
def stats(short_code: str, db: db_dependency):
    url_record = crud.get_url_by_code(db, short_code)
    if not url_record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Short code not found")
    return schemas.Stats_Response(
        original_url=url_record.original_url,
        short_code=url_record.short_code,
        clicks=url_record.clicks,
        created_at=url_record.created_at,
    )