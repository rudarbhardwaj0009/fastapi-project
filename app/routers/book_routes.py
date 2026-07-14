from typing import Optional

from fastapi import APIRouter, HTTPException, status

from app.data.book_data import books

from app.models.books_models import (
    BookCreate,
    BookUpdate,
    BookPatch,
    BookResponse,
    BookActionResponse
)

router = APIRouter(
    prefix="/books",
    tags=["Books"]
)


@router.get("", response_model=list[BookResponse])
def get_books(
    genre: Optional[str] = None,
    language: Optional[str] = None
):

    filtered_books = books

    if genre:
        filtered_books = [
            book for book in filtered_books
            if book["genre"].lower() == genre.lower()
        ]

    if language:
        filtered_books = [
            book for book in filtered_books
            if book["language"].lower() == language.lower()
        ]

    return filtered_books


@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int):

    for book in books:
        if book["id"] == book_id:
            return book

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book not found"
    )


@router.post(
    "",
    response_model=BookActionResponse,
    status_code=status.HTTP_201_CREATED
)
def create_book(book: BookCreate):

    for existing_book in books:
        if existing_book["title"].lower() == book.title.lower():
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Book already exists"
            )

    new_id = max((b["id"] for b in books), default=0) + 1

    new_book = {
        "id": new_id,
        "title": book.title,
        "author": book.author,
        "genre": book.genre,
        "language": book.language,
        "internal_note": "Added by admin",
        "created_by": "trainer"
    }

    books.append(new_book)

    return {
        "message": "Book Created Successfully",
        "book": new_book
    }


@router.put("/{book_id}", response_model=BookActionResponse)
def update_book(book_id: int, book: BookUpdate):

    for existing_book in books:

        if existing_book["id"] == book_id:

            existing_book["title"] = book.title
            existing_book["author"] = book.author
            existing_book["genre"] = book.genre
            existing_book["language"] = book.language

            return {
                "message": "Book Updated Successfully",
                "book": existing_book
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book not found"
    )


@router.patch("/{book_id}", response_model=BookActionResponse)
def patch_book(book_id: int, book: BookPatch):

    for existing_book in books:

        if existing_book["id"] == book_id:

            if book.title is not None:
                existing_book["title"] = book.title

            if book.author is not None:
                existing_book["author"] = book.author

            if book.genre is not None:
                existing_book["genre"] = book.genre

            if book.language is not None:
                existing_book["language"] = book.language

            return {
                "message": "Book Patched Successfully",
                "book": existing_book
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book not found"
    )


@router.delete("/{book_id}", response_model=BookActionResponse)
def delete_book(book_id: int):

    for existing_book in books:

        if existing_book["id"] == book_id:

            books.remove(existing_book)

            return {
                "message": "Book Deleted Successfully",
                "book": existing_book
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book not found"
    )