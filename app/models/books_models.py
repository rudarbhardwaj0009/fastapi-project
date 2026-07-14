from typing import Optional
from pydantic import BaseModel


class BookCreate(BaseModel):
    title: str
    author: str
    genre: str
    language: str


class BookUpdate(BaseModel):
    title: str
    author: str
    genre: str
    language: str


class BookPatch(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    genre: Optional[str] = None
    language: Optional[str] = None


class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    genre: str
    language: str


class BookActionResponse(BaseModel):
    message: str
    book: BookResponse