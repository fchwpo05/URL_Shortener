from sqlalchemy.orm import Session
from . import models,utils_base62
from typing import cast

def get_url_by_original(db: Session, original_url: str):
    """Check if a URL already exists in DB"""
    return db.query(models.URL).filter(models.URL.original_url == original_url).first()


def Shortened_URL(db: Session, original_URL : str):
    existing = get_url_by_original(db, original_URL)
    if existing:
        return existing, True
    
    entry_orignalURL = models.URL(original_url = original_URL)
    db.add(entry_orignalURL)
    db.commit()
    db.refresh(entry_orignalURL)

    short_URL = utils_base62.encode_Base62(entry_orignalURL.id)
    entry_orignalURL.short_code = cast(str, short_URL)
    db.commit()
    db.refresh(entry_orignalURL)
    return entry_orignalURL, False


def get_url_by_code(db: Session, short_code: str):
    return db.query(models.URL).filter(models.URL.short_code == short_code).first()


def increment_clicks(db: Session, url: models.URL):
    url.clicks += 1
    db.commit()
    db.refresh(url)
    return url