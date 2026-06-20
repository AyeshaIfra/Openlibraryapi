# Open Library API

A FastAPI application that allows users to create books using an ISBN number.

The API validates ISBN input, fetches book information from Open Library, stores valid books in PostgreSQL, and prevents duplicates.

---

## Features

- Create book using ISBN
- ISBN validation
- Fetch book details from Open Library API
- Store books in PostgreSQL
- Duplicate ISBN detection
- Error handling
- Unit testing using pytest
- Swagger documentation

---

## Tech Stack

- Python 3.12
- FastAPI
- PostgreSQL
- SQLAlchemy
- AsyncPG
- HTTPX
- Pytest

---

## Project Structure

```text
open-library-api/
│
├── .env
├── requirements.txt
├── README.md
│
├── app/
│
├── api/
│   └── books.py
│
├── core/
│   └── config.py
│
├── db/
│   ├── base.py
│   └── session.py
│
├── models/
│   └── book.py
│
├── repositories/
│   └── book_repository.py
│
├── schemas/
│   └── book.py
│
├── services/
│   ├── book_service.py
│   └── openlibrary_service.py
│
├── tests/
│   └── test_books.py
│
└── main.py
```

---

## Installation

Clone project:

```bash
git clone <repository-url>
```

Move into project:

```bash
cd open-library-api
```

Create virtual environment:

```bash
python -m venv venv
```

Activate:

Windows

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create `.env`

```env
DATABASE_URL=postgresql+asyncpg://postgres:YOUR_PASSWORD@localhost/books_db

OPEN_LIBRARY_BASE_URL=https://openlibrary.org

HTTP_TIMEOUT=10
```

Replace:

```text
YOUR_PASSWORD
```

with PostgreSQL password.

---

## Database Setup

Open pgAdmin

Create database:

```text
books_db
```

Tables are created automatically.

---

## Run Application

Start server:

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoint

### Create Book

POST

```text
/books
```

Request:

```json
{
  "isbn": "9780140328721"
}
```

Success:

```json
{
  "id": 1,
  "isbn": "9780140328721",
  "title": "Fantastic Mr. Fox"
}
```

---

## Validation Cases

### Invalid ISBN

Status:

```text
422
```

### Missing ISBN

Status:

```text
422
```

### Duplicate ISBN

Status:

```text
409
```

Example:

```json
{
  "detail": "ISBN already exists"
}
```

### Book Not Found

Status:

```text
404
```

Example:

```json
{
  "detail": "Book not found"
}
```

---

## Running Tests

Run:

```bash
python -m pytest
```

Expected:

```text
3 passed
```

---

## Author

Ayesha Ifra