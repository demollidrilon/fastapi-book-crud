from sqlalchemy.orm import Session
from sqlalchemy import asc, desc
from db.models.books import Book
from schemas.books import BookCreate, BookUpdate

def create_new_book(book: BookCreate, db: Session):
    book_object = Book(
        title=book.title,
        author=book.author,
        description=book.description,
        rating=book.rating
    )
    db.add(book_object)
    db.commit()
    db.refresh(book_object)
    return book_object

def list_books(
    db: Session,
    skip: int = 0,
    limit: int = 50,
    q: str | None = None,
    author: str | None = None,
    min_rating: int | None = None,
    max_rating: int | None = None,
    sort_by: str = "id",
    sort_dir: str = "asc",
):
    query = db.query(Book)

    if q:
        like = f"%{q}%"
        query = query.filter((Book.title.ilike(like)) | (Book.description.ilike(like)))
    if author:
        query = query.filter(Book.author == author)
    if min_rating is not None:
        query = query.filter(Book.rating >= min_rating)
    if max_rating is not None:
        query = query.filter(Book.rating <= max_rating)

    sort_field = {
        "id": Book.id,
        "title": Book.title,
        "author": Book.author,
        "rating": Book.rating,
    }.get(sort_by, Book.id)

    order = asc if sort_dir.lower() != "desc" else desc
    query = query.order_by(order(sort_field))

    return query.offset(skip).limit(limit).all()

def retrieve_book(id: int, db: Session):
    return db.query(Book).filter(Book.id == id).first()

def update_book(id: int, book_update: BookUpdate, db: Session):
    db_book = db.query(Book).filter(Book.id == id).first()
    if not db_book:
        return None
    data = book_update.model_dump(exclude_unset = True)
    for field, value in data.items():
        setattr(db_book, field, value)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def delete_book(id: int, db: Session) -> bool:
    db_book = db.query(Book).filter(Book.id == id).first()
    if not db_book:
        return False
    db.delete(db_book)
    db.commit()
    return True

def count_books(
    db: Session,
    q: str | None = None,
    author: str | None = None,
    min_rating: int | None = None,
    max_rating: int | None = None,
):
    query = db.query(Book)
    if q:
        like = f"%{q}%"
        query = query.filter((Book.title.ilike(like)) | (Book.description.ilike(like)))
    if author:
        query = query.filter(Book.author == author)
    if min_rating is not None:
        query = query.filter(Book.rating >= min_rating)
    if max_rating is not None:
        query = query.filter(Book.rating <= max_rating)
    return query.count()