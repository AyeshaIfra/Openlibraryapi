from app.models.book import Book

from app.services.openlibrary_service import (
    openlibrary_service
)

from app.repositories.book_repository import (
    book_repo
)


class BookService:

    async def create(
        self,
        isbn,
        session
    ):

        existing = await (
            book_repo.get_by_isbn(
                session,
                isbn
            )
        )

        if existing:
            raise Exception(
                "Duplicate"
            )

        data = await (
            openlibrary_service.fetch_book(
                isbn
            )
        )

        if not data:
            raise Exception(
                "Book not found"
            )

        book = Book(
            isbn=isbn,
            title=data.get(
                "title",
                "Unknown"
            )
        )

        return await (
            book_repo.create(
                session,
                book
            )
        )


book_service = BookService()