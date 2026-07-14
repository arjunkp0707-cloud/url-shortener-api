from pydantic import BaseModel

class URLCreate(BaseModel):
    original_url: str

class URLInfo(BaseModel):
    short_code: str
    original_url: str
    clicks: int

    class Config:
        orm_mode = True