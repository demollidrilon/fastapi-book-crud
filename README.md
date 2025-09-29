# Book CRUD API

A **FastAPI project** that provides a RESTful API for managing books.  
It demonstrates best practices in API design with **CRUD operations, pagination, filtering, sorting, validation, error handling, and structured logging**.  

---

## Features

- Create, read, update, and delete books
- Pagination, filtering, and sorting
- Input validation with Pydantic
- SQLAlchemy ORM with SQLite (easily switchable to PostgreSQL)
- Centralized error handling with trace IDs
- Structured logging (console + file rotation)
- Clean project structure (schemas, repositories, routers, middleware)
- Ready for extension (JWT auth, Alembic migrations, Docker)

---

## Project Structure

```
book-crud/
│
├── api_project/
│   ├── apis/
│   │   └── version1/route_books.py   # Book endpoints
│   ├── core/                         # Config, logging, error handlers
│   ├── db/                           # Database models & session
│   ├── middlewares/                  # Logging middleware
│   ├── schemas/                      # Pydantic models
│   ├── main.py                       # FastAPI entrypoint
│   └── sqlite3.db                    # SQLite database
│
├── virtual/                          # Virtual environment (ignored)
├── requirements.txt
└── README.md
```

---

##  How to Run

1. **Clone the repo**
   ```bash
   git clone https://github.com/demollidrilon/book-crud-fastapi.git
   cd book-crud-fastapi/api_project
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate   # Mac/Linux
   venv\Scripts\activate      # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the API**
   ```bash
   uvicorn main:app --reload
   ```

Then open: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## API Endpoints

### Books
- `POST   /books/` → Create a new book  
- `GET    /books/` → List all books (with pagination/filtering/sorting)  
- `GET    /books/{id}` → Get book by ID  
- `PUT    /books/{id}` → Replace a book  
- `PATCH  /books/{id}` → Update part of a book  
- `DELETE /books/{id}` → Delete a book  

---

## Example Usage

**Create a Book**
```bash
curl -X POST "http://127.0.0.1:8000/books/" \\
-H "Content-Type: application/json" \\
-d '{
  "title": "Clean Architecture",
  "author": "Robert C. Martin",
  "description": "A timeless software engineering book.",
  "rating": 95
}'
```

**Get All Books**
```bash
curl "http://127.0.0.1:8000/books?skip=0&limit=5&sort_by=rating&sort_dir=desc"
```

Response:
```json
{
  "total": 1,
  "items": [
    {
      "id": 1,
      "title": "Clean Architecture",
      "author": "Robert C. Martin",
      "description": "A timeless software engineering book.",
      "rating": 95
    }
  ]
}
```

---

## Tech Stack

- [FastAPI](https://fastapi.tiangolo.com/) — modern, high-performance Python API framework  
- [SQLAlchemy](https://www.sqlalchemy.org/) — ORM for database models and queries  
- [Pydantic](https://docs.pydantic.dev/) — Data validation  
- [Uvicorn](https://www.uvicorn.org/) — ASGI server  
- [SQLite](https://www.sqlite.org/) — Simple DB for development (easily replaceable with PostgreSQL)  

---

## License
MIT — free for personal and commercial use.
