from pydantic import BaseModel, HttpUrl
from datetime import datetime

class Shorten_Request(BaseModel):
    url: HttpUrl

class Shorten_Response(BaseModel):
    short_url: str
    short_code: str
    original_url: str
    already_Exists : bool

class Stats_Response(BaseModel):
    original_url: str
    short_code: str
    clicks: int
    created_at: datetime
