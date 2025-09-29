from typing import List, Literal
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from schemas.books import BookCreate, BookRead, BookUpdate, PaginatedBooks
from db.session import get_db
from db.repository.books import (
    create_new_book, list_books, retrieve_book, update_book, delete_book, count_books
)

router = APIRouter(prefix="/books", tags=["books"])

@router.post("/", response_model = BookRead, status_code = status.HTTP_201_CREATED)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    return create_new_book(book = book, db = db)

@router.get("/", response_model = PaginatedBooks)
def read_all_books(
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge = 1, le = 200),
    q: str | None = Query(None),
    author: str | None = None,
    min_rating: int | None = Query(None, ge = 1, le = 100),
    max_rating: int | None = Query(None, ge = 1, le = 100),
    sort_by: Literal["id", "title", "author", "rating"] = "id",
    sort_dir: Literal["asc", "desc"] = "asc",
):
    items = list_books(
        db = db, skip = skip, limit = limit, q = q, author = author,
        min_rating = min_rating, max_rating = max_rating,
        sort_by = sort_by, sort_dir = sort_dir,
    )
    total = count_books(db = db, q = q, author = author, min_rating = min_rating, max_rating = max_rating)
    return {"total": total, "items": items}

@router.get("/{id}", response_model = BookRead)
def read_book_by(id: int, db: Session = Depends(get_db)):
    book = retrieve_book(id = id, db = db)
    if not book:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                            detail = f"Book with id {id} does not exist!")
    return book

@router.put("/{id}", response_model = BookRead)
def put_book(id: int, book: BookUpdate, db: Session = Depends(get_db)):
    updated = update_book(id = id, book_update = book, db = db)
    if not updated:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                            detail = f"Book with id {id} does not exist!")
    return updated

@router.patch("/{id}", response_model = BookRead)
def patch_book(id: int, book: BookUpdate, db: Session = Depends(get_db)):
    updated = update_book(id = id, book_update = book, db = db)
    if not updated:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                            detail = f"Book with id {id} does not exist!")
    return updated

@router.delete("/{id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_book(id: int, db: Session = Depends(get_db)):
    ok = delete_book(id = id, db = db)
    if not ok:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                            detail = f"Book with id {id} does not exist!")
    return Response(status_code = status.HTTP_204_NO_CONTENT)